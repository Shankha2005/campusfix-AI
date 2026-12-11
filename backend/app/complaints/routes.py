from flask import Blueprint, request
from flask_jwt_extended import jwt_required
from app.common.constants import Roles
from app.common.decorators import role_required
from app.common.response import success_response
from app.complaints.services import (
    add_comment_to_complaint,
    create_category,
    create_complaint,
    escalate_complaint,
    get_all_categories,
    get_complaint_detail,
    get_complaints_for_current_user,
    reject_complaint,
    reopen_complaint,
    save_complaint_image,
    seed_complaint_categories,
    update_complaint_status,
)

categories_bp = Blueprint("categories", __name__, url_prefix="/api/categories")
complaints_bp = Blueprint("complaints", __name__, url_prefix="/api/complaints")

@categories_bp.get("")
@jwt_required()
def list_categories():
    categories = get_all_categories(active_only=True)

    return success_response(
        message="Complaint categories fetched successfully",
        data=categories,
        status_code=200,
    )

@categories_bp.post("")
@jwt_required()
@role_required(Roles.SUPER_ADMIN)
def add_category():
    category = create_category(request.get_json(silent=True) or {})

    return success_response(
        message="Complaint category created successfully",
        data=category,
        status_code=201,
    )

@categories_bp.post("/seed")
@jwt_required()
@role_required(Roles.SUPER_ADMIN)
def seed_categories():
    categories = seed_complaint_categories()

    return success_response(
        message="Complaint categories seeded successfully",
        data=categories,
        status_code=200,
    )

@complaints_bp.post("")
@jwt_required()
@role_required(Roles.STUDENT)
def submit_complaint():
    complaint = create_complaint(request.get_json(silent=True) or {})
    return success_response(
        message="Complaint submitted successfully",
        data=complaint,
        status_code=201,
    )

@complaints_bp.get("")
@jwt_required()
def list_complaints():
    complaints = get_complaints_for_current_user()

    return success_response(
        message="Complaints fetched successfully",
        data=complaints,
        status_code=200,
    )

@complaints_bp.get("/<int:complaint_id>")
@jwt_required()
def get_complaint(complaint_id):
    complaint = get_complaint_detail(complaint_id)

    return success_response(
        message="Complaint fetched successfully",
        data=complaint,
        status_code=200,
    )

@complaints_bp.post("/<int:complaint_id>/comments")
@jwt_required()
def add_comment(complaint_id):
    complaint = add_comment_to_complaint(
        complaint_id,
        request.get_json(silent=True) or {},
    )

    return success_response(
        message="Comment added successfully",
        data=complaint,
        status_code=201,
    )

@complaints_bp.post("/<int:complaint_id>/status")
@jwt_required()
def update_status(complaint_id):
    complaint = update_complaint_status(
        complaint_id,
        request.get_json(silent=True) or {},
    )
    return success_response(
        message="Complaint status updated successfully",
        data=complaint,
        status_code=200,
    )

@complaints_bp.post("/<int:complaint_id>/images")
@jwt_required()
def upload_complaint_image(complaint_id):
    file = request.files.get("image")
    image_type = request.form.get("image_type", "complaint")

    complaint = save_complaint_image(
        complaint_id=complaint_id,
        file=file,
        image_type=image_type,
    )

    return success_response(
        message="Complaint image uploaded successfully",
        data=complaint,
        status_code=201,
    )


@complaints_bp.post("/<int:complaint_id>/reopen")
@jwt_required()
def reopen(complaint_id):
    complaint = reopen_complaint(
        complaint_id,
        request.get_json(silent=True) or {},
    )

    return success_response(
        message="Complaint reopened successfully",
        data=complaint,
        status_code=200,
    )


@complaints_bp.post("/<int:complaint_id>/escalate")
@jwt_required()
def escalate(complaint_id):
    complaint = escalate_complaint(
        complaint_id,
        request.get_json(silent=True) or {},
    )

    return success_response(
        message="Complaint escalated successfully",
        data=complaint,
        status_code=200,
    )

@complaints_bp.post("/<int:complaint_id>/reject")
@jwt_required()
def reject(complaint_id):
    complaint = reject_complaint(
        complaint_id,
        request.get_json(silent=True) or {},
    )

    return success_response(
        message="Complaint rejected successfully",
        data=complaint,
        status_code=200,
    )