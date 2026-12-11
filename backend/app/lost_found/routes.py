from flask import Blueprint, request
from flask_jwt_extended import jwt_required

from app.common.response import success_response
from app.lost_found.services import (
    create_claim,
    create_lost_found_item,
    get_lost_found_item_detail,
    get_lost_found_items,
    get_matches_for_current_user,
    review_claim,
)


lost_found_bp = Blueprint("lost_found", __name__, url_prefix="/api/lost-found")


@lost_found_bp.post("/lost")
@jwt_required()
def submit_lost_item():
    data = dict(request.form) if request.form else (request.get_json(silent=True) or {})
    file = request.files.get("image")

    item = create_lost_found_item(
        data=data,
        lost_or_found="lost",
        file=file,
    )

    return success_response(
        message="Lost item submitted successfully",
        data=item,
        status_code=201,
    )


@lost_found_bp.post("/found")
@jwt_required()
def submit_found_item():
    data = dict(request.form) if request.form else (request.get_json(silent=True) or {})
    file = request.files.get("image")

    item = create_lost_found_item(
        data=data,
        lost_or_found="found",
        file=file,
    )

    return success_response(
        message="Found item submitted successfully",
        data=item,
        status_code=201,
    )


@lost_found_bp.get("")
@jwt_required()
def list_lost_found_items():
    items = get_lost_found_items()

    return success_response(
        message="Lost/found items fetched successfully",
        data=items,
        status_code=200,
    )


@lost_found_bp.get("/matches")
@jwt_required()
def list_matches():
    matches = get_matches_for_current_user()

    return success_response(
        message="Lost/found matches fetched successfully",
        data=matches,
        status_code=200,
    )


@lost_found_bp.get("/<int:item_id>")
@jwt_required()
def get_lost_found_item(item_id):
    item = get_lost_found_item_detail(item_id)

    return success_response(
        message="Lost/found item fetched successfully",
        data=item,
        status_code=200,
    )


@lost_found_bp.post("/<int:item_id>/claim")
@jwt_required()
def claim_item(item_id):
    claim = create_claim(
        item_id=item_id,
        data=request.get_json(silent=True) or {},
    )

    return success_response(
        message="Claim request submitted successfully",
        data=claim,
        status_code=201,
    )


@lost_found_bp.put("/claims/<int:claim_id>/review")
@jwt_required()
def review_claim_route(claim_id):
    data = request.get_json(silent=True) or {}
    claim = review_claim(
        claim_id=claim_id,
        data=data,
    )

    return success_response(
        message="Claim reviewed successfully",
        data=claim,
        status_code=200,
    )