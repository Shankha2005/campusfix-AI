from app.common.constants import VALID_ISSUE_TYPES
from app.common.errors import ValidationError
from app.common.validators import require_fields
from app.complaints.status_flow import is_valid_status


def validate_create_complaint_payload(data: dict) -> None:
    require_fields(data, ["title", "description", "issue_type"])

    title = data.get("title", "").strip()
    description = data.get("description", "").strip()
    issue_type = data.get("issue_type")

    if len(title) < 5:
        raise ValidationError(message="Complaint title must be at least 5 characters long")

    if len(description) < 10:
        raise ValidationError(message="Complaint description must be at least 10 characters long")

    if issue_type not in VALID_ISSUE_TYPES:
        allowed = ", ".join(sorted(VALID_ISSUE_TYPES))
        raise ValidationError(message=f"Invalid issue_type. Allowed values: {allowed}")

    if issue_type == "hostel":
        if not data.get("hostel_id"):
            raise ValidationError(message="hostel_id is required for hostel issues")

    affected_students_count = data.get("affected_students_count", 1)

    try:
        affected_students_count = int(affected_students_count)
    except (TypeError, ValueError):
        raise ValidationError(message="affected_students_count must be a valid number")

    if affected_students_count < 1:
        raise ValidationError(message="affected_students_count must be at least 1")

def validate_comment_payload(data: dict) -> None:
    require_fields(data, ["comment"])

    if len(data["comment"].strip()) < 2:
        raise ValidationError(message="Comment is too short")

def validate_status_update_payload(data: dict) -> None:
    require_fields(data, ["status"])

    if not is_valid_status(data["status"]):
        raise ValidationError(message="Invalid complaint status")

def validate_reject_payload(data: dict) -> None:
    require_fields(data, ["reason"])

    if len(data["reason"].strip()) < 5:
        raise ValidationError(message="Reject reason must be at least 5 characters long")

def validate_escalate_payload(data: dict) -> None:
    note = data.get("note")

    if note is not None and len(note.strip()) < 3:
        raise ValidationError(message="Escalation note is too short")

def validate_reopen_payload(data: dict) -> None:
    require_fields(data, ["reason"])

    if len(data["reason"].strip()) < 5:
        raise ValidationError(message="Reopen reason must be at least 5 characters long")