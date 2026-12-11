from flask import Blueprint
from flask_jwt_extended import jwt_required

from app.common.response import success_response
from app.dashboard.services import (
    get_admin_dashboard,
    get_secretary_dashboard,
    get_student_dashboard,
    get_warden_dashboard,
    get_worker_dashboard,
)


dashboard_bp = Blueprint("dashboard", __name__, url_prefix="/api/dashboard")


@dashboard_bp.get("/student")
@jwt_required()
def student_dashboard():
    data = get_student_dashboard()

    return success_response(
        message="Student dashboard fetched successfully",
        data=data,
        status_code=200,
    )


@dashboard_bp.get("/warden")
@jwt_required()
def warden_dashboard():
    data = get_warden_dashboard()

    return success_response(
        message="Warden dashboard fetched successfully",
        data=data,
        status_code=200,
    )


@dashboard_bp.get("/worker")
@jwt_required()
def worker_dashboard():
    data = get_worker_dashboard()

    return success_response(
        message="Worker dashboard fetched successfully",
        data=data,
        status_code=200,
    )


@dashboard_bp.get("/secretary")
@jwt_required()
def secretary_dashboard():
    data = get_secretary_dashboard()

    return success_response(
        message="Secretary dashboard fetched successfully",
        data=data,
        status_code=200,
    )


@dashboard_bp.get("/admin")
@jwt_required()
def admin_dashboard():
    data = get_admin_dashboard()

    return success_response(
        message="Admin dashboard fetched successfully",
        data=data,
        status_code=200,
    )