from datetime import datetime, timezone

from app.assignments.models import ComplaintAssignment
from app.auth.services import get_current_user
from app.common.constants import ComplaintStatus, IssueType, Roles
from app.common.errors import ForbiddenError
from app.complaints.models import Complaint
from app.extensions import db
from app.feedback.models import Feedback
from app.lost_found.models import LostFoundItem
from app.users.models import User


PENDING_STATUSES = {
    ComplaintStatus.SUBMITTED,
    ComplaintStatus.AI_CLASSIFIED,
    ComplaintStatus.ROUTED,
    ComplaintStatus.ASSIGNED,
    ComplaintStatus.IN_PROGRESS,
    ComplaintStatus.WAITING_FOR_MATERIAL,
    ComplaintStatus.WAITING_FOR_APPROVAL,
    ComplaintStatus.REOPENED,
    ComplaintStatus.ESCALATED,
}

RESOLVED_STATUSES = {
    ComplaintStatus.RESOLVED,
    ComplaintStatus.STUDENT_CONFIRMED,
}


def count_by_status(query):
    result = {}

    for complaint in query.all():
        result[complaint.status] = result.get(complaint.status, 0) + 1

    return result


def count_by_field(items, field_getter):
    result = {}

    for item in items:
        key = field_getter(item) or "Unknown"
        result[key] = result.get(key, 0) + 1

    return result


def serialize_recent_complaint(complaint):
    return {
        "id": complaint.id,
        "title": complaint.title,
        "issue_type": complaint.issue_type,
        "status": complaint.status,
        "priority": complaint.priority,
        "created_at": complaint.created_at.isoformat() if complaint.created_at else None,
    }


def get_student_dashboard() -> dict:
    current_user = get_current_user()

    if current_user.role.name != Roles.STUDENT:
        raise ForbiddenError(message="Only students can access student dashboard")

    complaints_query = Complaint.query.filter_by(student_id=current_user.id)

    total = complaints_query.count()
    pending = complaints_query.filter(Complaint.status.in_(PENDING_STATUSES)).count()
    resolved = complaints_query.filter(Complaint.status.in_(RESOLVED_STATUSES)).count()
    reopened = complaints_query.filter_by(status=ComplaintStatus.REOPENED).count()

    recent_complaints = (
        complaints_query.order_by(Complaint.created_at.desc())
        .limit(5)
        .all()
    )

    lost_found_count = LostFoundItem.query.filter_by(user_id=current_user.id).count()

    return {
        "total_complaints": total,
        "pending_complaints": pending,
        "resolved_complaints": resolved,
        "reopened_complaints": reopened,
        "lost_found_reports": lost_found_count,
        "recent_complaints": [
            serialize_recent_complaint(complaint)
            for complaint in recent_complaints
        ],
    }


def get_warden_dashboard() -> dict:
    current_user = get_current_user()

    if current_user.role.name not in {Roles.WARDEN, Roles.SUPER_ADMIN}:
        raise ForbiddenError(message="Only wardens can access warden dashboard")

    hostel_complaints = Complaint.query.filter_by(issue_type=IssueType.HOSTEL).all()

    pending = sum(1 for complaint in hostel_complaints if complaint.status in PENDING_STATUSES)
    critical = sum(1 for complaint in hostel_complaints if complaint.priority == "Critical")

    block_wise_counts = count_by_field(
        hostel_complaints,
        lambda complaint: complaint.block.block_name if complaint.block else "No Block",
    )

    hostel_wise_counts = count_by_field(
        hostel_complaints,
        lambda complaint: complaint.hostel.name if complaint.hostel else "Unknown Hostel",
    )

    worker_assignments = ComplaintAssignment.query.all()

    worker_performance = {}

    for assignment in worker_assignments:
        worker_name = assignment.assigned_to_user.name if assignment.assigned_to_user else "Unknown Worker"

        if worker_name not in worker_performance:
            worker_performance[worker_name] = {
                "assigned": 0,
                "resolved": 0,
            }

        worker_performance[worker_name]["assigned"] += 1

        if assignment.status == ComplaintStatus.RESOLVED:
            worker_performance[worker_name]["resolved"] += 1

    return {
        "hostel_complaints": len(hostel_complaints),
        "pending_assignments": pending,
        "critical_complaints": critical,
        "block_wise_counts": block_wise_counts,
        "hostel_wise_counts": hostel_wise_counts,
        "worker_performance_summary": worker_performance,
    }


def get_worker_dashboard() -> dict:
    current_user = get_current_user()

    if current_user.role.name != Roles.WORKER:
        raise ForbiddenError(message="Only workers can access worker dashboard")

    assignments = ComplaintAssignment.query.filter_by(assigned_to=current_user.id).all()

    assigned = len(assignments)
    in_progress = sum(1 for assignment in assignments if assignment.status == ComplaintStatus.IN_PROGRESS)
    resolved = sum(1 for assignment in assignments if assignment.status == ComplaintStatus.RESOLVED)

    resolution_hours = []

    for assignment in assignments:
        complaint = assignment.complaint

        if complaint and complaint.created_at and complaint.resolved_at:
            delta = complaint.resolved_at - complaint.created_at
            resolution_hours.append(round(delta.total_seconds() / 3600, 2))

    average_resolution_time = (
        round(sum(resolution_hours) / len(resolution_hours), 2)
        if resolution_hours
        else None
    )

    return {
        "assigned_tasks": assigned,
        "in_progress_tasks": in_progress,
        "resolved_tasks": resolved,
        "average_resolution_time_hours": average_resolution_time,
    }


def get_secretary_dashboard() -> dict:
    current_user = get_current_user()

    if current_user.role.name not in {Roles.SECRETARY, Roles.SUPER_ADMIN}:
        raise ForbiddenError(message="Only secretaries can access secretary dashboard")

    department_complaints = Complaint.query.filter(Complaint.issue_type != IssueType.HOSTEL).all()

    pending = sum(1 for complaint in department_complaints if complaint.status in PENDING_STATUSES)

    category_wise_counts = count_by_field(
        department_complaints,
        lambda complaint: complaint.category.name if complaint.category else "Uncategorized",
    )

    issue_type_counts = count_by_field(
        department_complaints,
        lambda complaint: complaint.issue_type,
    )

    return {
        "department_complaints": len(department_complaints),
        "pending_complaints": pending,
        "category_wise_counts": category_wise_counts,
        "issue_type_counts": issue_type_counts,
    }


def get_admin_dashboard() -> dict:
    current_user = get_current_user()

    if current_user.role.name != Roles.SUPER_ADMIN:
        raise ForbiddenError(message="Only super admins can access admin dashboard")

    complaints = Complaint.query.all()

    complaints_by_status = count_by_field(
        complaints,
        lambda complaint: complaint.status,
    )

    complaints_by_category = count_by_field(
        complaints,
        lambda complaint: complaint.category.name if complaint.category else "Uncategorized",
    )

    complaints_by_hostel = count_by_field(
        complaints,
        lambda complaint: complaint.hostel.name if complaint.hostel else "No Hostel",
    )

    feedback_rows = Feedback.query.all()

    feedback_average = None

    if feedback_rows:
        feedback_average = round(
            sum(feedback.rating for feedback in feedback_rows) / len(feedback_rows),
            2,
        )

    resolved_complaints = [
        complaint
        for complaint in complaints
        if complaint.created_at and complaint.resolved_at
    ]

    resolution_times = [
        (complaint.resolved_at - complaint.created_at).total_seconds() / 3600
        for complaint in resolved_complaints
    ]

    average_resolution_time = (
        round(sum(resolution_times) / len(resolution_times), 2)
        if resolution_times
        else None
    )

    return {
        "total_users": User.query.count(),
        "total_complaints": len(complaints),
        "complaints_by_status": complaints_by_status,
        "complaints_by_category": complaints_by_category,
        "complaints_by_hostel": complaints_by_hostel,
        "average_resolution_time_hours": average_resolution_time,
        "feedback_average": feedback_average,
        "generated_at": datetime.now(timezone.utc).isoformat(),
    }