from flask import Blueprint, request
from flask_jwt_extended import jwt_required

from app.common.response import success_response
from app.ml_integration.services import (
    classify_complaint_service,
    duplicate_service,
    lost_found_match_service,
    priority_service,
    route_service,
)


ml_bp = Blueprint("ml", __name__, url_prefix="/api/ml")


@ml_bp.post("/classify")
@jwt_required()
def classify():
    result = classify_complaint_service(request.get_json(silent=True) or {})

    return success_response(
        message="Complaint classified successfully",
        data=result,
        status_code=200,
    )


@ml_bp.post("/priority")
@jwt_required()
def priority():
    result = priority_service(request.get_json(silent=True) or {})

    return success_response(
        message="Priority scored successfully",
        data=result,
        status_code=200,
    )


@ml_bp.post("/duplicates")
@jwt_required()
def duplicates():
    result = duplicate_service(request.get_json(silent=True) or {})

    return success_response(
        message="Duplicate detection completed successfully",
        data=result,
        status_code=200,
    )


@ml_bp.post("/route")
@jwt_required()
def route():
    result = route_service(request.get_json(silent=True) or {})

    return success_response(
        message="Routing recommendation created successfully",
        data=result,
        status_code=200,
    )


@ml_bp.post("/lost-found-match")
@jwt_required()
def lost_found_match():
    result = lost_found_match_service(request.get_json(silent=True) or {})

    return success_response(
        message="Lost/found matching completed successfully",
        data=result,
        status_code=200,
    )