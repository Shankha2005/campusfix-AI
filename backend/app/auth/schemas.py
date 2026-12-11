from app.common.validators import require_fields, validate_email
from app.common.errors import ValidationError
from app.common.constants import VALID_GENDERS, VALID_ROLES


def validate_signup_payload(data: dict) -> None:
    require_fields(data, ["name", "email", "password"])

    validate_email(data["email"])

    if len(data["password"]) < 6:
        raise ValidationError(message="Password must be at least 6 characters long")

    role = data.get("role")
    if role and role not in VALID_ROLES:
        raise ValidationError(message="Invalid role")

    gender = data.get("gender")
    if gender and gender not in VALID_GENDERS:
        raise ValidationError(message="Invalid gender")


def validate_login_payload(data: dict) -> None:
    require_fields(data, ["email", "password"])
    validate_email(data["email"])


def validate_profile_update_payload(data: dict) -> None:
    allowed_fields = {
        "name",
        "phone",
        "gender",
        "roll_number",
        "room_number",
        "year",
        "department_name",
        "staff_type",
        "allowed_hostel_gender",
        "is_available",
    }

    invalid_fields = set(data.keys()) - allowed_fields

    if invalid_fields:
        invalid = ", ".join(sorted(invalid_fields))
        raise ValidationError(message=f"Invalid profile field(s): {invalid}")

    if "gender" in data and data["gender"] not in VALID_GENDERS:
        raise ValidationError(message="Invalid gender")