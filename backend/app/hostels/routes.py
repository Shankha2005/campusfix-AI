from flask import Blueprint, request
from flask_jwt_extended import jwt_required

from app.common.constants import Roles
from app.common.decorators import role_required
from app.common.response import success_response
from app.hostels.services import (
    create_block,
    create_hostel,
    delete_hostel,
    get_all_hostels,
    get_blocks_for_hostel,
    get_hostel_by_id,
    seed_hostels,
    update_hostel,
)


hostels_bp = Blueprint("hostels", __name__, url_prefix="/api/hostels")


@hostels_bp.get("")
@jwt_required()
def list_hostels():
    hostels = get_all_hostels()

    return success_response(
        message="Hostels fetched successfully",
        data=hostels,
        status_code=200,
    )


@hostels_bp.post("")
@jwt_required()
@role_required(Roles.SUPER_ADMIN)
def add_hostel():
    hostel = create_hostel(request.get_json(silent=True) or {})

    return success_response(
        message="Hostel created successfully",
        data=hostel,
        status_code=201,
    )


@hostels_bp.get("/<int:hostel_id>")
@jwt_required()
def get_hostel(hostel_id):
    hostel = get_hostel_by_id(hostel_id)

    return success_response(
        message="Hostel fetched successfully",
        data=hostel,
        status_code=200,
    )


@hostels_bp.put("/<int:hostel_id>")
@jwt_required()
@role_required(Roles.SUPER_ADMIN)
def edit_hostel(hostel_id):
    hostel = update_hostel(hostel_id, request.get_json(silent=True) or {})

    return success_response(
        message="Hostel updated successfully",
        data=hostel,
        status_code=200,
    )


@hostels_bp.delete("/<int:hostel_id>")
@jwt_required()
@role_required(Roles.SUPER_ADMIN)
def remove_hostel(hostel_id):
    delete_hostel(hostel_id)

    return success_response(
        message="Hostel deleted successfully",
        data=None,
        status_code=200,
    )


@hostels_bp.get("/<int:hostel_id>/blocks")
@jwt_required()
def list_blocks(hostel_id):
    blocks = get_blocks_for_hostel(hostel_id)

    return success_response(
        message="Hostel blocks fetched successfully",
        data=blocks,
        status_code=200,
    )


@hostels_bp.post("/<int:hostel_id>/blocks")
@jwt_required()
@role_required(Roles.SUPER_ADMIN)
def add_block(hostel_id):
    block = create_block(hostel_id, request.get_json(silent=True) or {})

    return success_response(
        message="Hostel block created successfully",
        data=block,
        status_code=201,
    )


@hostels_bp.post("/seed")
@jwt_required()
@role_required(Roles.SUPER_ADMIN)
def seed_hostel_data():
    hostels = seed_hostels()

    return success_response(
        message="Hostel seed data created successfully",
        data=hostels,
        status_code=200,
    )