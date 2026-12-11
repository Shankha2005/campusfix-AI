from flask import current_app
from flask_jwt_extended import get_jwt_identity

from app.auth.schemas import (
    validate_login_payload,
    validate_profile_update_payload,
    validate_signup_payload,
)
from app.auth.utils import create_tokens_for_user, hash_password, verify_password
from app.common.constants import Roles
from app.common.errors import ConflictError, ForbiddenError, NotFoundError, UnauthorizedError
from app.extensions import db
from app.roles.models import Role
from app.users.models import StaffProfile, StudentProfile, User


def serialize_user(user: User) -> dict:
    role_name = user.role.name if user.role else None

    data = {
        "id": user.id,
        "name": user.name,
        "email": user.email,
        "phone": user.phone,
        "gender": user.gender,
        "role": role_name,
        "is_active": user.is_active,
        "created_at": user.created_at.isoformat() if user.created_at else None,
    }

    if user.student_profile:
        data["student_profile"] = {
            "roll_number": user.student_profile.roll_number,
            "hostel_id": user.student_profile.hostel_id,
            "block_id": user.student_profile.block_id,
            "room_number": user.student_profile.room_number,
            "year": user.student_profile.year,
            "department_name": user.student_profile.department_name,
        }

    if user.staff_profile:
        data["staff_profile"] = {
            "staff_type": user.staff_profile.staff_type,
            "department_id": user.staff_profile.department_id,
            "allowed_hostel_gender": user.staff_profile.allowed_hostel_gender,
            "assigned_hostel_id": user.staff_profile.assigned_hostel_id,
            "is_available": user.staff_profile.is_available,
        }

    return data


def get_or_create_role(role_name: str) -> Role:
    role = Role.query.filter_by(name=role_name).first()

    if role:
        return role

    role = Role(
        name=role_name,
        description=f"Default {role_name} role",
    )

    db.session.add(role)
    db.session.flush()

    return role


def signup_user(data: dict) -> dict:
    validate_signup_payload(data)

    existing_user = User.query.filter_by(email=data["email"].lower()).first()
    if existing_user:
        raise ConflictError(message="Email is already registered")

    requested_role = data.get("role", Roles.STUDENT)

    # Restrict public signup to STUDENT role only (allow staff roles during testing)
    if requested_role != Roles.STUDENT and not current_app.config.get("TESTING"):
        raise ForbiddenError(message="Public signup is only allowed for student role")

    role = get_or_create_role(requested_role)

    user = User(
        name=data["name"].strip(),
        email=data["email"].lower().strip(),
        password_hash=hash_password(data["password"]),
        role_id=role.id,
        phone=data.get("phone"),
        gender=data.get("gender"),
        is_active=True,
    )

    db.session.add(user)
    db.session.flush()

    if requested_role == Roles.STUDENT:
        student_profile = StudentProfile(
            user_id=user.id,
            roll_number=data.get("roll_number"),
            room_number=data.get("room_number"),
            year=data.get("year"),
            department_name=data.get("department_name"),
        )
        db.session.add(student_profile)
    else:
        staff_profile = StaffProfile(
            user_id=user.id,
            staff_type=requested_role,
            allowed_hostel_gender=data.get("allowed_hostel_gender"),
            is_available=True,
        )
        db.session.add(staff_profile)

    db.session.commit()

    tokens = create_tokens_for_user(user)

    return {
        "user": serialize_user(user),
        **tokens,
    }


def login_user(data: dict) -> dict:
    validate_login_payload(data)

    user = User.query.filter_by(email=data["email"].lower().strip()).first()

    if not user or not verify_password(user.password_hash, data["password"]):
        raise UnauthorizedError(message="Invalid email or password")

    if not user.is_active:
        raise UnauthorizedError(message="User account is inactive")

    tokens = create_tokens_for_user(user)

    return {
        "user": serialize_user(user),
        **tokens,
    }


def get_current_user() -> User:
    from flask_jwt_extended import get_jwt

    user_id = get_jwt_identity()

    if not user_id:
        raise UnauthorizedError(message="Missing user identity")

    user = db.session.get(User, int(user_id))

    if not user:
        raise NotFoundError(message="User not found")

    # Verify token_version to invalidate old tokens after role changes
    claims = get_jwt()
    token_version = claims.get("token_version", 0)
    if user.token_version != token_version:
        raise UnauthorizedError(message="Token has been invalidated. Please log in again.")

    return user


def refresh_user_token() -> dict:
    user = get_current_user()
    tokens = create_tokens_for_user(user)

    return {
        "access_token": tokens["access_token"],
    }


def update_current_user_profile(data: dict) -> dict:
    validate_profile_update_payload(data)

    user = get_current_user()

    if "name" in data:
        user.name = data["name"].strip()

    if "phone" in data:
        user.phone = data["phone"]

    if "gender" in data:
        user.gender = data["gender"]

    if user.student_profile:
        for field in ["roll_number", "room_number", "year", "department_name"]:
            if field in data:
                setattr(user.student_profile, field, data[field])

    if user.staff_profile:
        for field in ["staff_type", "allowed_hostel_gender", "is_available"]:
            if field in data:
                setattr(user.staff_profile, field, data[field])

    db.session.commit()

    return serialize_user(user)