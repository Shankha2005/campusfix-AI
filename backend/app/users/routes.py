from flask import Blueprint, request
from flask_jwt_extended import jwt_required

from app.common.constants import Roles
from app.common.decorators import role_required
from app.common.response import success_response
from app.users.services import (
    delete_user,
    get_user_by_id,
    get_users_by_role,
    update_user,
)


users_bp = Blueprint("users", __name__, url_prefix="/api/users")


@users_bp.get("")
@jwt_required()
@role_required(Roles.SUPER_ADMIN)
def list_users():
    users = get_users_by_role()

    return success_response(
        message="Users fetched successfully",
        data=users,
        status_code=200,
    )


@users_bp.get("/workers")
@jwt_required()
def list_workers():
    users = get_users_by_role(Roles.WORKER)

    return success_response(
        message="Workers fetched successfully",
        data=users,
        status_code=200,
    )


@users_bp.get("/wardens")
@jwt_required()
def list_wardens():
    users = get_users_by_role(Roles.WARDEN)

    return success_response(
        message="Wardens fetched successfully",
        data=users,
        status_code=200,
    )


@users_bp.get("/secretaries")
@jwt_required()
def list_secretaries():
    users = get_users_by_role(Roles.SECRETARY)

    return success_response(
        message="Secretaries fetched successfully",
        data=users,
        status_code=200,
    )


@users_bp.get("/<int:user_id>")
@jwt_required()
@role_required(Roles.SUPER_ADMIN)
def get_user(user_id):
    user = get_user_by_id(user_id)

    return success_response(
        message="User fetched successfully",
        data=user,
        status_code=200,
    )


@users_bp.put("/<int:user_id>")
@jwt_required()
@role_required(Roles.SUPER_ADMIN)
def edit_user(user_id):
    user = update_user(user_id, request.get_json(silent=True) or {})

    return success_response(
        message="User updated successfully",
        data=user,
        status_code=200,
    )


@users_bp.delete("/<int:user_id>")
@jwt_required()
@role_required(Roles.SUPER_ADMIN)
def remove_user(user_id):
    delete_user(user_id)

    return success_response(
        message="User deleted successfully",
        data=None,
        status_code=200,
    )