from flask import Blueprint, request
from flask_jwt_extended import jwt_required

from app.assignments.services import (
    create_assignment,
    get_my_tasks,
    resolve_assignment,
    update_assignment_status,
)
from app.common.constants import Roles
from app.common.decorators import role_required
from app.common.response import success_response


assignments_bp = Blueprint("assignments", __name__, url_prefix="/api/assignments")


@assignments_bp.post("")
@jwt_required()
@role_required(Roles.WARDEN, Roles.SECRETARY, Roles.SUPER_ADMIN)
def assign_complaint():
    assignment = create_assignment(request.get_json(silent=True) or {})

    return success_response(
        message="Complaint assigned successfully",
        data=assignment,
        status_code=201,
    )


@assignments_bp.get("/my-tasks")
@jwt_required()
def my_tasks():
    tasks = get_my_tasks()

    return success_response(
        message="Assigned tasks fetched successfully",
        data=tasks,
        status_code=200,
    )


@assignments_bp.put("/<int:assignment_id>/status")
@jwt_required()
def update_status(assignment_id):
    assignment = update_assignment_status(
        assignment_id,
        request.get_json(silent=True) or {},
    )

    return success_response(
        message="Assignment status updated successfully",
        data=assignment,
        status_code=200,
    )


@assignments_bp.post("/<int:assignment_id>/resolve")
@jwt_required()
def resolve(assignment_id):
    assignment = resolve_assignment(
        assignment_id,
        request.get_json(silent=True) or {},
    )

    return success_response(
        message="Assignment resolved successfully",
        data=assignment,
        status_code=200,
    )