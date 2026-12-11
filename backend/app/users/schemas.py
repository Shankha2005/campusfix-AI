from app.common.errors import ValidationError
from app.common.validators import validate_email


def validate_user_update_payload(data: dict) -> None:
    allowed_fields = {
        "name",
        "email",
        "phone",
        "gender",
        "is_active",
    }

    invalid_fields = set(data.keys()) - allowed_fields

    if invalid_fields:
        invalid = ", ".join(sorted(invalid_fields))
        raise ValidationError(message=f"Invalid user field(s): {invalid}")

    if "email" in data:
        validate_email(data["email"])