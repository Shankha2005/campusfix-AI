from flask import Blueprint, request
from flask_jwt_extended import jwt_required

from app.common.response import success_response
from app.feedback.services import (
    get_all_feedback,
    get_feedback_for_complaint,
    submit_feedback,
)


feedback_bp = Blueprint("feedback", __name__, url_prefix="/api/feedback")


@feedback_bp.post("")
@jwt_required()
def create_feedback():
    feedback = submit_feedback(request.get_json(silent=True) or {})

    return success_response(
        message="Feedback submitted successfully",
        data=feedback,
        status_code=201,
    )


@feedback_bp.get("")
@jwt_required()
def list_feedback():
    feedback = get_all_feedback()

    return success_response(
        message="Feedback fetched successfully",
        data=feedback,
        status_code=200,
    )


@feedback_bp.get("/complaint/<int:complaint_id>")
@jwt_required()
def complaint_feedback(complaint_id):
    feedback = get_feedback_for_complaint(complaint_id)

    return success_response(
        message="Complaint feedback fetched successfully",
        data=feedback,
        status_code=200,
    )