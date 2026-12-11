from flask import Blueprint, request
from flask_jwt_extended import jwt_required

from app.common.constants import Roles
from app.common.decorators import role_required
from app.common.response import success_response
from app.departments.services import (
    create_department,
    delete_department,
    get_all_departments,
    get_department_by_id,
    seed_departments,
    update_department,
)


departments_bp = Blueprint("departments", __name__, url_prefix="/api/departments")


@departments_bp.get("")
@jwt_required()
def list_departments():
    departments = get_all_departments()

    return success_response(
        message="Departments fetched successfully",
        data=departments,
        status_code=200,
    )


@departments_bp.post("")
@jwt_required()
@role_required(Roles.SUPER_ADMIN)
def add_department():
    department = create_department(request.get_json(silent=True) or {})

    return success_response(
        message="Department created successfully",
        data=department,
        status_code=201,
    )


@departments_bp.get("/<int:department_id>")
@jwt_required()
def get_department(department_id):
    department = get_department_by_id(department_id)

    return success_response(
        message="Department fetched successfully",
        data=department,
        status_code=200,
    )


@departments_bp.put("/<int:department_id>")
@jwt_required()
@role_required(Roles.SUPER_ADMIN)
def edit_department(department_id):
    department = update_department(department_id, request.get_json(silent=True) or {})

    return success_response(
        message="Department updated successfully",
        data=department,
        status_code=200,
    )


@departments_bp.delete("/<int:department_id>")
@jwt_required()
@role_required(Roles.SUPER_ADMIN)
def remove_department(department_id):
    delete_department(department_id)

    return success_response(
        message="Department deleted successfully",
        data=None,
        status_code=200,
    )


@departments_bp.post("/seed")
@jwt_required()
@role_required(Roles.SUPER_ADMIN)
def seed_department_data():
    departments = seed_departments()

    return success_response(
        message="Department seed data created successfully",
        data=departments,
        status_code=200,
    )