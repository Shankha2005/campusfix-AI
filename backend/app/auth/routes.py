from flask import Blueprint, request
from flask_jwt_extended import jwt_required

from app.auth.services import (
    get_current_user,
    login_user,
    refresh_user_token,
    serialize_user,
    signup_user,
    update_current_user_profile,
)
from app.common.response import success_response


auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")


@auth_bp.post("/signup")
def signup():
    result = signup_user(request.get_json(silent=True) or {})

    return success_response(
        message="Signup successful",
        data=result,
        status_code=201,
    )


@auth_bp.post("/login")
def login():
    result = login_user(request.get_json(silent=True) or {})

    return success_response(
        message="Login successful",
        data=result,
        status_code=200,
    )


@auth_bp.post("/refresh")
@jwt_required(refresh=True)
def refresh():
    result = refresh_user_token()

    return success_response(
        message="Token refreshed successfully",
        data=result,
        status_code=200,
    )


@auth_bp.get("/me")
@jwt_required()
def me():
    user = get_current_user()

    return success_response(
        message="Current user fetched successfully",
        data=serialize_user(user),
        status_code=200,
    )


@auth_bp.put("/profile")
@jwt_required()
def update_profile():
    user = update_current_user_profile(request.get_json(silent=True) or {})

    return success_response(
        message="Profile updated successfully",
        data=user,
        status_code=200,
    )


@auth_bp.post("/logout")
@jwt_required()
def logout():
    return success_response(
        message="Logout successful",
        data=None,
        status_code=200,
    )