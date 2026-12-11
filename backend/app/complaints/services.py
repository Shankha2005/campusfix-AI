import os
from datetime import datetime, timezone
from uuid import uuid4

from werkzeug.utils import secure_filename

from app.auth.services import get_current_user
from app.common.constants import ComplaintStatus, IssueType, Roles
from app.common.errors import ForbiddenError, NotFoundError, ValidationError
from app.common.validators import is_allowed_file, require_fields
from app.complaints.models import (
    Complaint,
    ComplaintCategory,
    ComplaintComment,
    ComplaintImage,
    ComplaintStatusHistory,
)
from app.complaints.schemas import (
    serialize_complaint_detail,
    serialize_complaint_summary,
    serialize_category,
)
from app.complaints.status_flow import can_transition
from app.complaints.validators import (
    validate_comment_payload,
    validate_create_complaint_payload,
    validate_escalate_payload,
    validate_reject_payload,
    validate_reopen_payload,
    validate_status_update_payload,
)
from app.departments.models import Department
from app.departments.routing_rules import CATEGORY_TO_DEPARTMENT
from app.extensions import db
from app.hostels.services import detect_gender_zone
# ML imports with fallback to ml.src modules
try:
    from app.ml.classifier import classify_text, route_issue
    from app.ml.priority import score_text_priority
except ImportError:
    # Fallback to ml.src modules
    try:
        from ml.src.predict_category import predict_category as classify_text
        from ml.src.routing_engine import recommend_route as route_issue
        from ml.src.priority_scoring import score_priority as score_text_priority
    except ImportError:
        # Final fallback: define stub functions
        def classify_text(text: str) -> dict | None:
            return None

        def route_issue(text: str, category: str | None = None) -> dict | None:
            return None

        def score_text_priority(
            description: str,
            category: str | None = None,
            affected_count: int = 1,
        ) -> tuple[str, float]:
            return "Medium", 0.5
from app.notifications.services import create_notification


COMPLAINT_CATEGORY_SEED_DATA = [
    {
        "name": "Hostel Maintenance",
        "description": "General hostel maintenance issues.",
        "default_priority": "Medium",
    },
    {
        "name": "Hostel Administration",
        "description": "Hostel administrative complaints and concerns.",
        "default_priority": "Medium",
    },
    {
        "name": "Water",
        "description": "Water supply, drinking water, bathroom water, and leakage issues.",
        "default_priority": "High",
    },
    {
        "name": "Electricity",
        "description": "Fan, light, switch, socket, power outage, spark, and exposed wire issues.",
        "default_priority": "High",
    },
    {
        "name": "Furniture",
        "description": "Broken bed, chair, table, cupboard, door, or window issues.",
        "default_priority": "Medium",
    },
    {
        "name": "Laundry",
        "description": "Washing machine, laundry service, and missing laundry issues.",
        "default_priority": "Medium",
    },
    {
        "name": "Cleaning",
        "description": "Room, corridor, washroom, and garbage cleaning issues.",
        "default_priority": "Low",
    },
    {
        "name": "Washroom",
        "description": "Washroom maintenance, water, cleaning, and repair issues.",
        "default_priority": "Medium",
    },
    {
        "name": "Mess / Food",
        "description": "Food quality, hygiene, menu, billing, and mess timing issues.",
        "default_priority": "Medium",
    },
    {
        "name": "Internet / Network",
        "description": "Wi-Fi, internet, LAN, and network connectivity issues.",
        "default_priority": "Medium",
    },
    {
        "name": "Bus / Transport",
        "description": "Bus delay, bus breakdown, route, crowding, and transport issues.",
        "default_priority": "Medium",
    },
    {
        "name": "Lost and Found",
        "description": "Lost item, found item, and claim request cases.",
        "default_priority": "Low",
    },
    {
        "name": "Gym / Sports Facility",
        "description": "Gym, sports equipment, and sports facility issues.",
        "default_priority": "Medium",
    },
    {
        "name": "Ground / Court Facility",
        "description": "Ground, court, indoor/outdoor facility, and booking issues.",
        "default_priority": "Medium",
    },
    {
        "name": "Sports Equipment Issue",
        "description": "Missing, damaged, or unavailable sports equipment.",
        "default_priority": "Medium",
    },
    {
        "name": "Gymkhana Issue",
        "description": "General gymkhana and sports administration issues.",
        "default_priority": "Medium",
    },
    {
        "name": "Security / Safety",
        "description": "Broken lock, unsafe area, suspicious activity, lighting, and emergency issues.",
        "default_priority": "High",
    },
    {
        "name": "Noise Complaint",
        "description": "Noise-related hostel or campus disturbance.",
        "default_priority": "Low",
    },
    {
        "name": "General Campus Issue",
        "description": "General campus facility issue not covered by other categories.",
        "default_priority": "Low",
    },
    {
        "name": "Official Hostel Request",
        "description": "Official hostel request such as permission, documents, or formal warden request.",
        "default_priority": "Medium",
    },
    {
        "name": "Room Permission / Hostel Pass",
        "description": "Room permission, hostel pass, and related formal request.",
        "default_priority": "Medium",
    },
    {
        "name": "Other",
        "description": "Other issue type.",
        "default_priority": "Low",
    },
]


OFFICIAL_REQUEST_CATEGORIES = {
    "Official Hostel Request",
    "Room Permission / Hostel Pass",
    "Hostel Administration",
}


SAFETY_KEYWORDS = {
    "spark",
    "electric spark",
    "exposed wire",
    "fire",
    "fire risk",
    "broken lock",
    "security threat",
    "unsafe",
    "suspicious",
    "emergency",
    "danger",
    "dangerous",
}


def create_category(data: dict) -> dict:
    require_fields(data, ["name"])

    name = data["name"].strip()

    existing = ComplaintCategory.query.filter_by(name=name).first()
    if existing:
        raise ValidationError(message="Complaint category already exists")

    category = ComplaintCategory(
        name=name,
        description=data.get("description"),
        default_priority=data.get("default_priority", "Medium"),
        is_active=bool(data.get("is_active", True)),
    )

    db.session.add(category)
    db.session.commit()

    return serialize_category(category)


def get_all_categories(active_only: bool = False) -> list[dict]:
    query = ComplaintCategory.query

    if active_only:
        query = query.filter_by(is_active=True)

    categories = query.order_by(ComplaintCategory.name.asc()).all()
    return [serialize_category(category) for category in categories]


def seed_complaint_categories() -> list[dict]:
    for category_data in COMPLAINT_CATEGORY_SEED_DATA:
        category = ComplaintCategory.query.filter_by(name=category_data["name"]).first()

        if not category:
            category = ComplaintCategory(
                name=category_data["name"],
                description=category_data["description"],
                default_priority=category_data["default_priority"],
                is_active=True,
            )
            db.session.add(category)
        else:
            category.description = category_data["description"]
            category.default_priority = category_data["default_priority"]
            category.is_active = True

    db.session.commit()

    return get_all_categories()


def get_category_from_payload(data: dict) -> ComplaintCategory | None:
    category_id = data.get("category_id")
    category_name = data.get("category_name")

    if category_id:
        category = db.session.get(ComplaintCategory, int(category_id))
        if not category:
            raise NotFoundError(message="Complaint category not found")
        return category

    if category_name:
        category = ComplaintCategory.query.filter_by(name=category_name).first()
        if not category:
            raise NotFoundError(message="Complaint category not found")
        return category

    return None


def get_department_for_category(category: ComplaintCategory | None) -> Department | None:
    if not category:
        return None

    department_name = CATEGORY_TO_DEPARTMENT.get(category.name)

    if not department_name:
        return None

    return Department.query.filter_by(name=department_name).first()


def is_safety_risk_text(text: str) -> bool:
    text_lower = text.lower()
    return any(keyword in text_lower for keyword in SAFETY_KEYWORDS)


def calculate_basic_priority(
    category: ComplaintCategory | None,
    description: str,
    affected_students_count: int,
) -> tuple[str, float]:

    if is_safety_risk_text(description):
        return "Critical", 0.95

    if affected_students_count >= 20:
        return "High", 0.8

    if category:
        if category.default_priority == "High":
            return "High", 0.75
        if category.default_priority == "Low":
            return "Low", 0.25

    return "Medium", 0.5


def add_status_history(
    complaint: Complaint,
    old_status: str | None,
    new_status: str,
    changed_by: int,
    note: str | None = None,
) -> ComplaintStatusHistory:
    history = ComplaintStatusHistory(
        complaint_id=complaint.id,
        old_status=old_status,
        new_status=new_status,
        changed_by=changed_by,
        note=note,
    )

    db.session.add(history)
    return history


def notify_student_about_complaint(
    complaint: Complaint,
    title: str,
    message: str,
    notification_type: str,
) -> None:
    create_notification(
        user_id=complaint.student_id,
        title=title,
        message=message,
        notification_type=notification_type,
        related_entity_type="complaint",
        related_entity_id=complaint.id,
    )


def create_complaint(data: dict) -> dict:
    validate_create_complaint_payload(data)

    current_user = get_current_user()

    role_name = current_user.role.name if current_user.role else None
    if role_name != Roles.STUDENT:
        raise ForbiddenError(message="Only students can create complaints")

    issue_type = data["issue_type"]

    # Require hostel_id for hostel issues, fallback to student's profile hostel_id
    hostel_id = data.get("hostel_id")
    if issue_type == IssueType.HOSTEL:
        if not hostel_id:
            if current_user.student_profile and current_user.student_profile.hostel_id:
                hostel_id = current_user.student_profile.hostel_id
            else:
                raise ValidationError(message="hostel_id is required for hostel complaints")

    category = get_category_from_payload(data)
    department = get_department_for_category(category)

    affected_students_count = int(data.get("affected_students_count", 1))

    # ML-enhanced priority scoring
    ml_result = score_text_priority(
        text=data["description"],
        category=category.name if category else None,
        affected_students_count=affected_students_count,
    )
    priority, priority_score = ml_result["priority"], ml_result["priority_score"]

    # ML category classification fallback if no category provided
    predicted_category = category.name if category else None
    predicted_subcategory = data.get("predicted_subcategory")
    if not category:
        ml_category = classify_text(data["description"])
        if ml_category:
            predicted_category = ml_category.get("category")
            predicted_subcategory = ml_category.get("subcategory")
            # Try to find matching category in DB
            matched_category = ComplaintCategory.query.filter_by(name=predicted_category).first()
            if matched_category:
                category = matched_category
                department = get_department_for_category(category)

    # ML routing fallback
    routed_department = None
    if not department:
        route_result = route_issue(
            description=data["description"],
            category=predicted_category,
        )
        if route_result and route_result.get("department"):
            routed_dept = Department.query.filter_by(name=route_result["department"]).first()
            if routed_dept:
                department = routed_dept
                routed_department = route_result["department"]

    block_id = data.get("block_id")

    gender_zone = None
    if hostel_id:
        gender_zone = detect_gender_zone(
            hostel_id=int(hostel_id),
            block_id=int(block_id) if block_id else None,
        )

    category_name = category.name if category else None

    is_official_request = category_name in OFFICIAL_REQUEST_CATEGORIES
    is_safety_risk = is_safety_risk_text(data["description"])

    complaint = Complaint(
        title=data["title"].strip(),
        description=data["description"].strip(),
        issue_type=issue_type,
        student_id=current_user.id,
        category_id=category.id if category else None,
        predicted_category=predicted_category,
        predicted_subcategory=predicted_subcategory,
        priority=priority,
        priority_score=priority_score,
        status=ComplaintStatus.SUBMITTED,
        hostel_id=int(hostel_id) if hostel_id else None,
        block_id=int(block_id) if block_id else None,
        room_number=data.get("room_number"),
        floor=int(data["floor"]) if data.get("floor") not in [None, ""] else None,
        location_text=data.get("location_text"),
        department_id=department.id if department else None,
        affected_students_count=affected_students_count,
        is_official_request=is_official_request,
        is_safety_risk=is_safety_risk,
        gender_zone=gender_zone,
        ai_summary=None,
    )

    db.session.add(complaint)
    db.session.flush()

    add_status_history(
        complaint=complaint,
        old_status=None,
        new_status=ComplaintStatus.SUBMITTED,
        changed_by=current_user.id,
        note="Complaint submitted by student",
    )

    notify_student_about_complaint(
        complaint=complaint,
        title="Complaint submitted",
        message=f"Your complaint '{complaint.title}' has been submitted successfully.",
        notification_type="complaint_submitted",
    )

    db.session.commit()

    return serialize_complaint_detail(complaint)


def can_user_view_complaint(user, complaint: Complaint) -> bool:
    role_name = user.role.name if user.role else None

    if role_name == Roles.SUPER_ADMIN:
        return True

    if role_name == Roles.STUDENT:
        return complaint.student_id == user.id

    if role_name == Roles.WARDEN:
        # Wardens can view hostel complaints in their assigned hostel/gender zone
        if complaint.issue_type != IssueType.HOSTEL:
            return False
        if user.staff_profile and user.staff_profile.assigned_hostel_id:
            return complaint.hostel_id == user.staff_profile.assigned_hostel_id
        # Fallback: gender zone match
        if user.staff_profile and user.staff_profile.allowed_hostel_gender and complaint.gender_zone:
            return user.staff_profile.allowed_hostel_gender == complaint.gender_zone
        return False

    if role_name == Roles.SECRETARY:
        return complaint.issue_type != IssueType.HOSTEL

    if role_name == Roles.WORKER:
        # Workers can only view complaints assigned to them
        return complaint.assigned_to == user.id

    return False


def get_complaint_or_404(complaint_id: int) -> Complaint:
    complaint = db.session.get(Complaint, complaint_id)

    if not complaint:
        raise NotFoundError(message="Complaint not found")

    return complaint


def get_complaints_for_current_user() -> list[dict]:
    current_user = get_current_user()
    role_name = current_user.role.name if current_user.role else None

    query = Complaint.query

    if role_name == Roles.STUDENT:
        query = query.filter_by(student_id=current_user.id)

    elif role_name == Roles.WARDEN:
        query = query.filter(Complaint.issue_type == IssueType.HOSTEL)
        # Filter by assigned hostel
        if current_user.staff_profile and current_user.staff_profile.assigned_hostel_id:
            query = query.filter(Complaint.hostel_id == current_user.staff_profile.assigned_hostel_id)
        # Fallback: filter by gender zone
        elif current_user.staff_profile and current_user.staff_profile.allowed_hostel_gender:
            query = query.filter(Complaint.gender_zone == current_user.staff_profile.allowed_hostel_gender)

    elif role_name == Roles.SECRETARY:
        query = query.filter(Complaint.issue_type != IssueType.HOSTEL)

    elif role_name == Roles.WORKER:
        query = query.filter(Complaint.assigned_to == current_user.id)

    elif role_name == Roles.SUPER_ADMIN:
        query = query

    else:
        raise ForbiddenError(message="You do not have permission to view complaints")

    complaints = query.order_by(Complaint.created_at.desc()).all()

    return [serialize_complaint_summary(complaint) for complaint in complaints]


def get_complaint_detail(complaint_id: int) -> dict:
    current_user = get_current_user()
    complaint = get_complaint_or_404(complaint_id)

    if not can_user_view_complaint(current_user, complaint):
        raise ForbiddenError(message="You do not have permission to view this complaint")

    return serialize_complaint_detail(complaint)


def add_comment_to_complaint(complaint_id: int, data: dict) -> dict:
    validate_comment_payload(data)

    current_user = get_current_user()
    complaint = get_complaint_or_404(complaint_id)

    if not can_user_view_complaint(current_user, complaint):
        raise ForbiddenError(message="You do not have permission to comment on this complaint")

    role_name = current_user.role.name if current_user.role else None

    is_internal = bool(data.get("is_internal", False))

    if is_internal and role_name == Roles.STUDENT:
        raise ForbiddenError(message="Students cannot create internal comments")

    comment = ComplaintComment(
        complaint_id=complaint.id,
        user_id=current_user.id,
        comment=data["comment"].strip(),
        is_internal=is_internal,
    )

    db.session.add(comment)

    if role_name != Roles.STUDENT:
        notify_student_about_complaint(
            complaint=complaint,
            title="New update on your complaint",
            message=f"A new comment was added to your complaint '{complaint.title}'.",
            notification_type="complaint_comment",
        )

    db.session.commit()

    return serialize_complaint_detail(complaint)


def update_complaint_status(complaint_id: int, data: dict) -> dict:
    validate_status_update_payload(data)

    current_user = get_current_user()
    complaint = get_complaint_or_404(complaint_id)

    role_name = current_user.role.name if current_user.role else None

    allowed_roles = {
        Roles.WARDEN,
        Roles.WORKER,
        Roles.SECRETARY,
        Roles.SUPER_ADMIN,
    }

    if role_name not in allowed_roles:
        raise ForbiddenError(message="You do not have permission to update complaint status")

    new_status = data["status"]
    old_status = complaint.status

    if not can_transition(old_status, new_status):
        raise ValidationError(message=f"Cannot move complaint from {old_status} to {new_status}")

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

    notify_student_about_complaint(
        complaint=complaint,
        title="Complaint status updated",
        message=f"Your complaint '{complaint.title}' status changed from {old_status} to {new_status}.",
        notification_type="complaint_status_updated",
    )

    db.session.commit()

    return serialize_complaint_detail(complaint)


def reopen_complaint(complaint_id: int, data: dict) -> dict:
    validate_reopen_payload(data)

    current_user = get_current_user()
    complaint = get_complaint_or_404(complaint_id)

    role_name = current_user.role.name if current_user.role else None

    if role_name != Roles.STUDENT or complaint.student_id != current_user.id:
        raise ForbiddenError(message="Only the complaint owner can reopen this complaint")

    if complaint.status != ComplaintStatus.RESOLVED:
        raise ValidationError(message="Only resolved complaints can be reopened")

    old_status = complaint.status
    complaint.status = ComplaintStatus.REOPENED
    complaint.resolved_at = None

    add_status_history(
        complaint=complaint,
        old_status=old_status,
        new_status=ComplaintStatus.REOPENED,
        changed_by=current_user.id,
        note=data["reason"].strip(),
    )

    notify_student_about_complaint(
        complaint=complaint,
        title="Complaint reopened",
        message=f"Your complaint '{complaint.title}' has been reopened.",
        notification_type="complaint_reopened",
    )

    db.session.commit()

    return serialize_complaint_detail(complaint)


def escalate_complaint(complaint_id: int, data: dict) -> dict:
    validate_escalate_payload(data)

    current_user = get_current_user()
    complaint = get_complaint_or_404(complaint_id)

    role_name = current_user.role.name if current_user.role else None

    allowed_roles = {
        Roles.WARDEN,
        Roles.SECRETARY,
        Roles.SUPER_ADMIN,
    }

    if role_name not in allowed_roles:
        raise ForbiddenError(message="You do not have permission to escalate this complaint")

    old_status = complaint.status

    if not can_transition(old_status, ComplaintStatus.ESCALATED):
        raise ValidationError(message=f"Cannot move complaint from {old_status} to Escalated")

    complaint.status = ComplaintStatus.ESCALATED

    add_status_history(
        complaint=complaint,
        old_status=old_status,
        new_status=ComplaintStatus.ESCALATED,
        changed_by=current_user.id,
        note=data.get("note"),
    )

    notify_student_about_complaint(
        complaint=complaint,
        title="Complaint escalated",
        message=f"Your complaint '{complaint.title}' has been escalated for higher review.",
        notification_type="complaint_escalated",
    )

    db.session.commit()

    return serialize_complaint_detail(complaint)


def reject_complaint(complaint_id: int, data: dict) -> dict:
    validate_reject_payload(data)

    current_user = get_current_user()
    complaint = get_complaint_or_404(complaint_id)

    role_name = current_user.role.name if current_user.role else None

    allowed_roles = {
        Roles.WARDEN,
        Roles.SECRETARY,
        Roles.SUPER_ADMIN,
    }

    if role_name not in allowed_roles:
        raise ForbiddenError(message="You do not have permission to reject this complaint")

    old_status = complaint.status

    if not can_transition(old_status, ComplaintStatus.REJECTED):
        raise ValidationError(message=f"Cannot move complaint from {old_status} to Rejected")

    complaint.status = ComplaintStatus.REJECTED

    add_status_history(
        complaint=complaint,
        old_status=old_status,
        new_status=ComplaintStatus.REJECTED,
        changed_by=current_user.id,
        note=data["reason"].strip(),
    )

    notify_student_about_complaint(
        complaint=complaint,
        title="Complaint rejected",
        message=f"Your complaint '{complaint.title}' was rejected. Reason: {data['reason'].strip()}",
        notification_type="complaint_rejected",
    )

    db.session.commit()

    return serialize_complaint_detail(complaint)


def save_complaint_image(complaint_id: int, file, image_type: str = "complaint") -> dict:
    current_user = get_current_user()
    complaint = get_complaint_or_404(complaint_id)

    if not can_user_view_complaint(current_user, complaint):
        raise ForbiddenError(message="You do not have permission to upload image for this complaint")

    if not file or not file.filename:
        raise ValidationError(message="Image file is required")

    from flask import current_app

    allowed_extensions = current_app.config.get("ALLOWED_IMAGE_EXTENSIONS", set())

    if not is_allowed_file(file.filename, allowed_extensions):
        raise ValidationError(message="Invalid image type. Allowed: png, jpg, jpeg, webp")

    safe_filename = secure_filename(file.filename)
    extension = safe_filename.rsplit(".", 1)[1].lower()
    unique_filename = f"{uuid4().hex}.{extension}"

    folder_name = "resolved_images" if image_type == "resolved" else "complaint_images"
    upload_dir = os.path.join(current_app.config["UPLOAD_FOLDER"], folder_name)
    os.makedirs(upload_dir, exist_ok=True)

    saved_path = os.path.join(upload_dir, unique_filename)
    file.save(saved_path)

    relative_path = os.path.join(folder_name, unique_filename).replace("\\", "/")

    image = ComplaintImage(
        complaint_id=complaint.id,
        image_path=relative_path,
        image_type=image_type,
        uploaded_by=current_user.id,
    )

    db.session.add(image)

    if current_user.id != complaint.student_id:
        notify_student_about_complaint(
            complaint=complaint,
            title="Image added to your complaint",
            message=f"An image was uploaded for your complaint '{complaint.title}'.",
            notification_type="complaint_image_uploaded",
        )

    db.session.commit()

    return serialize_complaint_detail(complaint)