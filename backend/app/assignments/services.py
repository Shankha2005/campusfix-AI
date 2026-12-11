from datetime import datetime, timezone

from app.assignments.models import ComplaintAssignment
from app.assignments.validators import (
    validate_assignment_payload,
    validate_assignment_status_payload,
    validate_resolution_payload,
)
from app.auth.services import get_current_user
from app.common.constants import (
    ComplaintStatus,
    HostelGenderType,
    IssueType,
    Roles,
    WorkerAccessType,
)
from app.common.errors import ForbiddenError, NotFoundError, ValidationError
from app.complaints.models import Complaint
from app.complaints.schemas import serialize_complaint_detail
from app.complaints.services import add_status_history
from app.complaints.status_flow import can_transition
from app.departments.models import Department
from app.departments.routing_rules import is_official_hostel_request_category
from app.extensions import db
from app.notifications.services import create_notification
from app.users.models import User


def serialize_assignment(assignment: ComplaintAssignment) -> dict:
    return {
        "id": assignment.id,
        "complaint_id": assignment.complaint_id,
        "assigned_by": assignment.assigned_by,
        "assigned_to": assignment.assigned_to,
        "department_id": assignment.department_id,
        "assignment_note": assignment.assignment_note,
        "status": assignment.status,
        "created_at": assignment.created_at.isoformat() if assignment.created_at else None,
        "updated_at": assignment.updated_at.isoformat() if assignment.updated_at else None,
        "complaint": serialize_complaint_detail(assignment.complaint),
    }


def get_complaint_or_404(complaint_id: int) -> Complaint:
    complaint = db.session.get(Complaint, complaint_id)

    if not complaint:
        raise NotFoundError(message="Complaint not found")

    return complaint


def get_user_or_404(user_id: int) -> User:
    user = db.session.get(User, user_id)

    if not user:
        raise NotFoundError(message="User not found")

    return user


def get_worker_or_404(worker_id: int) -> User:
    worker = get_user_or_404(worker_id)
    role_name = worker.role.name if worker.role else None

    if role_name != Roles.WORKER:
        raise ValidationError(message="Assigned user must be a worker")

    if not worker.staff_profile:
        raise ValidationError(message="Worker profile not found")

    if not worker.staff_profile.is_available:
        raise ValidationError(message="Worker is not available")

    return worker


def ensure_assigner_can_assign(assigner: User, complaint: Complaint) -> None:
    role_name = assigner.role.name if assigner.role else None

    if role_name == Roles.SUPER_ADMIN:
        return

    if role_name == Roles.WARDEN:
        if complaint.issue_type != IssueType.HOSTEL:
            raise ForbiddenError(message="Warden can assign only hostel complaints")
        # Warden hostel-scoping: only enforce restrictions if warden has explicit hostel/gender zone assignment
        if assigner.staff_profile:
            if assigner.staff_profile.assigned_hostel_id:
                if complaint.hostel_id != assigner.staff_profile.assigned_hostel_id:
                    raise ForbiddenError(message="Warden can only assign complaints for their assigned hostel")
            elif assigner.staff_profile.allowed_hostel_gender:
                if complaint.gender_zone != assigner.staff_profile.allowed_hostel_gender:
                    raise ForbiddenError(message="Warden can only assign complaints for their gender zone")
        return

    if role_name == Roles.SECRETARY:
        if complaint.issue_type == IssueType.HOSTEL:
            raise ForbiddenError(message="Secretary cannot assign hostel complaints")
        return

    raise ForbiddenError(message="You do not have permission to assign complaints")


def ensure_worker_gender_access(worker: User, complaint: Complaint) -> None:
    """
    Enforce hostel gender-zone worker assignment.

    Girls-zone complaint:
        allowed workers = girls_hostel or all_access (or legacy: girls, mixed, both, all)

    Boys-zone complaint:
        allowed workers = boys_hostel or all_access (or legacy: boys, mixed, both, all)
    """

    if complaint.issue_type != IssueType.HOSTEL:
        return

    worker_access_raw = worker.staff_profile.allowed_hostel_gender

    if not worker_access_raw:
        raise ValidationError(message="Worker hostel access type is not configured")

    # Valid access types (matching CheckConstraint on StaffProfile.allowed_hostel_gender)
    valid_access_types = {
        WorkerAccessType.BOYS_HOSTEL,
        WorkerAccessType.GIRLS_HOSTEL,
        WorkerAccessType.ALL,
        "boys",
        "girls",
        "mixed",
        "both",
        "all",
    }

    if worker_access_raw not in valid_access_types:
        raise ValidationError(message=f"Invalid worker access type: {worker_access_raw}")

    # Girls hostel complaint: allow girls_hostel, all_access, or legacy girls/mixed/both/all
    if complaint.gender_zone == HostelGenderType.GIRLS:
        allowed = {WorkerAccessType.GIRLS_HOSTEL, WorkerAccessType.ALL, "girls", "mixed", "both", "all"}
        if worker_access_raw not in allowed:
            raise ForbiddenError(message="Girls hostel complaint cannot be assigned to boys-only worker")

    # Boys hostel complaint: allow boys_hostel, all_access, or legacy boys/mixed/both/all
    if complaint.gender_zone == HostelGenderType.BOYS:
        allowed = {WorkerAccessType.BOYS_HOSTEL, WorkerAccessType.ALL, "boys", "mixed", "both", "all"}
        if worker_access_raw not in allowed:
            raise ForbiddenError(message="Boys hostel complaint cannot be assigned to girls-only worker")


def ensure_complaint_can_be_assigned_to_worker(complaint: Complaint) -> None:
    category_name = complaint.category.name if complaint.category else None

    if is_official_hostel_request_category(category_name):
        raise ValidationError(message="Official hostel requests must be handled by warden, not assigned to worker")

    if complaint.status in {ComplaintStatus.REJECTED, ComplaintStatus.STUDENT_CONFIRMED}:
        raise ValidationError(message="Closed complaints cannot be assigned")


def notify_assignment_created(assignment: ComplaintAssignment) -> None:
    complaint = assignment.complaint

    create_notification(
        user_id=assignment.assigned_to,
        title="New task assigned",
        message=f"You have been assigned complaint '{complaint.title}'.",
        notification_type="task_assigned",
        related_entity_type="complaint",
        related_entity_id=complaint.id,
    )

    create_notification(
        user_id=complaint.student_id,
        title="Complaint assigned",
        message=f"Your complaint '{complaint.title}' has been assigned to a worker.",
        notification_type="complaint_assigned",
        related_entity_type="complaint",
        related_entity_id=complaint.id,
    )


def create_assignment(data: dict) -> dict:
    validate_assignment_payload(data)

    current_user = get_current_user()

    complaint = get_complaint_or_404(int(data["complaint_id"]))
    worker = get_worker_or_404(int(data["assigned_to"]))

    ensure_assigner_can_assign(current_user, complaint)
    ensure_complaint_can_be_assigned_to_worker(complaint)
    ensure_worker_gender_access(worker, complaint)

    old_status = complaint.status

    if not can_transition(old_status, ComplaintStatus.ASSIGNED):
        raise ValidationError(message=f"Cannot move complaint from {old_status} to Assigned")

    complaint.assigned_to = worker.id
    complaint.status = ComplaintStatus.ASSIGNED

    department_id = complaint.department_id
    if data.get("department_id"):
        department = db.session.get(Department, int(data["department_id"]))
        if not department:
            raise NotFoundError(message="Department not found")
        department_id = department.id

    assignment = ComplaintAssignment(
        complaint_id=complaint.id,
        assigned_by=current_user.id,
        assigned_to=worker.id,
        department_id=department_id,
        assignment_note=data.get("assignment_note"),
        status=ComplaintStatus.ASSIGNED,
    )

    db.session.add(assignment)

    add_status_history(
        complaint=complaint,
        old_status=old_status,
        new_status=ComplaintStatus.ASSIGNED,
        changed_by=current_user.id,
        note=data.get("assignment_note") or "Complaint assigned to worker",
    )

    db.session.flush()
    notify_assignment_created(assignment)

    db.session.commit()

    return serialize_assignment(assignment)


def get_my_tasks() -> list[dict]:
    current_user = get_current_user()
    role_name = current_user.role.name if current_user.role else None

    if role_name != Roles.WORKER:
        raise ForbiddenError(message="Only workers can view assigned tasks")

    assignments = (
        ComplaintAssignment.query.filter_by(assigned_to=current_user.id)
        .order_by(ComplaintAssignment.created_at.desc())
        .all()
    )

    return [serialize_assignment(assignment) for assignment in assignments]


def get_assignment_or_404(assignment_id: int) -> ComplaintAssignment:
    assignment = db.session.get(ComplaintAssignment, assignment_id)

    if not assignment:
        raise NotFoundError(message="Assignment not found")

    return assignment


def ensure_worker_owns_assignment(worker: User, assignment: ComplaintAssignment) -> None:
    if assignment.assigned_to != worker.id:
        raise ForbiddenError(message="You cannot update this assignment")


def update_assignment_status(assignment_id: int, data: dict) -> dict:
    validate_assignment_status_payload(data)

    current_user = get_current_user()
    role_name = current_user.role.name if current_user.role else None

    if role_name != Roles.WORKER:
        raise ForbiddenError(message="Only workers can update assignment status")

    assignment = get_assignment_or_404(assignment_id)
    ensure_worker_owns_assignment(current_user, assignment)

    complaint = assignment.complaint

    old_status = complaint.status
    new_status = data["status"]

    if not can_transition(old_status, new_status):
        raise ValidationError(message=f"Cannot move complaint from {old_status} to {new_status}")

    assignment.status = new_status
    complaint.status = new_status

    if new_status == ComplaintStatus.RESOLVED:
        complaint.resolved_at = datetime.now(timezone.utc)

    add_status_history(
        complaint=complaint,
        old_status=old_status,
        new_status=new_status,
        changed_by=current_user.id,
        note=data.get("note"),
    )

    create_notification(
        user_id=complaint.student_id,
        title="Complaint task updated",
        message=f"Your complaint '{complaint.title}' status is now {new_status}.",
        notification_type="task_status_updated",
        related_entity_type="complaint",
        related_entity_id=complaint.id,
    )

    db.session.commit()

    return serialize_assignment(assignment)


def resolve_assignment(assignment_id: int, data: dict) -> dict:
    validate_resolution_payload(data)

    current_user = get_current_user()
    role_name = current_user.role.name if current_user.role else None

    if role_name != Roles.WORKER:
        raise ForbiddenError(message="Only workers can resolve assigned tasks")

    assignment = get_assignment_or_404(assignment_id)
    ensure_worker_owns_assignment(current_user, assignment)

    complaint = assignment.complaint

    old_status = complaint.status

    if not can_transition(old_status, ComplaintStatus.RESOLVED):
        raise ValidationError(message=f"Cannot move complaint from {old_status} to Resolved")

    assignment.status = ComplaintStatus.RESOLVED
    complaint.status = ComplaintStatus.RESOLVED
    complaint.resolved_at = datetime.now(timezone.utc)

    add_status_history(
        complaint=complaint,
        old_status=old_status,
        new_status=ComplaintStatus.RESOLVED,
        changed_by=current_user.id,
        note=data.get("note") or "Task resolved by worker",
    )

    create_notification(
        user_id=complaint.student_id,
        title="Complaint resolved",
        message=f"Your complaint '{complaint.title}' has been marked resolved. Please confirm if the issue is fixed.",
        notification_type="complaint_resolved",
        related_entity_type="complaint",
        related_entity_id=complaint.id,
    )

    db.session.commit()

    return serialize_assignment(assignment)