from app.auth.services import get_current_user
from app.common.constants import ComplaintStatus, Roles
from app.common.errors import ConflictError, ForbiddenError, NotFoundError, ValidationError
from app.common.validators import require_fields
from app.complaints.models import Complaint
from app.extensions import db
from app.feedback.models import Feedback
from app.feedback.schemas import serialize_feedback


def validate_feedback_payload(data: dict) -> None:
    require_fields(data, ["complaint_id", "rating", "issue_resolved"])

    try:
        rating = int(data["rating"])
    except (TypeError, ValueError):
        raise ValidationError(message="rating must be a number from 1 to 5")

    if rating < 1 or rating > 5:
        raise ValidationError(message="rating must be between 1 and 5")

    worker_behavior_rating = data.get("worker_behavior_rating")

    if worker_behavior_rating not in [None, ""]:
        try:
            worker_behavior_rating = int(worker_behavior_rating)
        except (TypeError, ValueError):
            raise ValidationError(message="worker_behavior_rating must be a number from 1 to 5")

        if worker_behavior_rating < 1 or worker_behavior_rating > 5:
            raise ValidationError(message="worker_behavior_rating must be between 1 and 5")


def get_complaint_or_404(complaint_id: int) -> Complaint:
    complaint = db.session.get(Complaint, complaint_id)

    if not complaint:
        raise NotFoundError(message="Complaint not found")

    return complaint


def submit_feedback(data: dict) -> dict:
    validate_feedback_payload(data)

    current_user = get_current_user()
    role_name = current_user.role.name if current_user.role else None

    if role_name != Roles.STUDENT:
        raise ForbiddenError(message="Only students can submit feedback")

    complaint = get_complaint_or_404(int(data["complaint_id"]))

    if complaint.student_id != current_user.id:
        raise ForbiddenError(message="You can submit feedback only for your own complaint")

    if complaint.status not in {
        ComplaintStatus.RESOLVED,
        ComplaintStatus.STUDENT_CONFIRMED,
    }:
        raise ValidationError(message="Feedback can be submitted only after complaint resolution")

    existing_feedback = Feedback.query.filter_by(
        complaint_id=complaint.id,
        student_id=current_user.id,
    ).first()

    if existing_feedback:
        raise ConflictError(message="Feedback already submitted for this complaint")

    feedback = Feedback(
        complaint_id=complaint.id,
        student_id=current_user.id,
        rating=int(data["rating"]),
        comment=data.get("comment"),
        issue_resolved=bool(data["issue_resolved"]),
        worker_behavior_rating=(
            int(data["worker_behavior_rating"])
            if data.get("worker_behavior_rating") not in [None, ""]
            else None
        ),
    )

    db.session.add(feedback)

    if feedback.issue_resolved:
        complaint.status = ComplaintStatus.STUDENT_CONFIRMED

    db.session.commit()

    return serialize_feedback(feedback)


def get_all_feedback() -> list[dict]:
    current_user = get_current_user()
    role_name = current_user.role.name if current_user.role else None

    if role_name not in {
        Roles.WARDEN,
        Roles.SECRETARY,
        Roles.SUPER_ADMIN,
    }:
        raise ForbiddenError(message="You do not have permission to view all feedback")

    feedback_rows = Feedback.query.order_by(Feedback.created_at.desc()).all()
    return [serialize_feedback(feedback) for feedback in feedback_rows]


def get_feedback_for_complaint(complaint_id: int) -> dict:
    current_user = get_current_user()
    complaint = get_complaint_or_404(complaint_id)

    role_name = current_user.role.name if current_user.role else None

    if role_name == Roles.STUDENT and complaint.student_id != current_user.id:
        raise ForbiddenError(message="You cannot view feedback for this complaint")

    if role_name not in {
        Roles.STUDENT,
        Roles.WARDEN,
        Roles.SECRETARY,
        Roles.SUPER_ADMIN,
    }:
        raise ForbiddenError(message="You do not have permission to view feedback")

    feedback = Feedback.query.filter_by(complaint_id=complaint.id).first()

    if not feedback:
        raise NotFoundError(message="Feedback not found")

    return serialize_feedback(feedback)