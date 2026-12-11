from flask import Blueprint
from flask_jwt_extended import jwt_required

from app.common.constants import Roles
from app.common.decorators import role_required
from app.common.response import success_response
from app.roles.services import get_all_roles, seed_default_roles


roles_bp = Blueprint("roles", __name__, url_prefix="/api/roles")


@roles_bp.get("")
@jwt_required()
def list_roles():
    roles = get_all_roles()

    return success_response(
        message="Roles fetched successfully",
        data=roles,
        status_code=200,
    )


@roles_bp.post("/seed")
@jwt_required()
@role_required(Roles.SUPER_ADMIN)
def seed_roles():
    roles = seed_default_roles()

    return success_response(
        message="Default roles seeded successfully",
        data=[role.name for role in roles],
        status_code=200,
    )