from app.common.constants import ComplaintStatus
from app.common.errors import ValidationError
from app.common.validators import require_fields


WORKER_ALLOWED_STATUSES = {
    ComplaintStatus.IN_PROGRESS,
    ComplaintStatus.WAITING_FOR_MATERIAL,
    ComplaintStatus.WAITING_FOR_APPROVAL,
    ComplaintStatus.RESOLVED,
}


def validate_assignment_payload(data: dict) -> None:
    require_fields(data, ["complaint_id", "assigned_to"])

    try:
        int(data["complaint_id"])
        int(data["assigned_to"])
    except (TypeError, ValueError):
        raise ValidationError(message="complaint_id and assigned_to must be valid IDs")


def validate_assignment_status_payload(data: dict) -> None:
    require_fields(data, ["status"])

    if data["status"] not in WORKER_ALLOWED_STATUSES:
        allowed = ", ".join(sorted(WORKER_ALLOWED_STATUSES))
        raise ValidationError(message=f"Worker can only update status to: {allowed}")


def validate_resolution_payload(data: dict) -> None:
    note = data.get("note")

    if note is not None and len(note.strip()) < 3:
        raise ValidationError(message="Resolution note is too short")