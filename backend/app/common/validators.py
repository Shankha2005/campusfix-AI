import re
from typing import Any

from app.common.errors import ValidationError

EMAIL_REGEX = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")

def require_fields(data: dict, required_fields: list[str]) -> None:
    missing = []

    for field in required_fields:
        value = data.get(field)

        if value is None:
            missing.append(field)
        elif isinstance(value, str) and not value.strip():
            missing.append(field)

    if missing:
        raise ValidationError(
            message=f"Missing required field(s): {', '.join(missing)}"
        )


def validate_email(email: str) -> None:
    """Validate email format."""

    if not email or not EMAIL_REGEX.match(email):
        raise ValidationError(message="Invalid email address")


def validate_choice(value: Any, allowed_values: set | list | tuple, field_name: str) -> None:
    """Validate if value belongs to allowed values."""

    if value not in allowed_values:
        allowed = ", ".join(str(item) for item in allowed_values)
        raise ValidationError(
            message=f"Invalid value for {field_name}. Allowed values: {allowed}"
        )


def is_allowed_file(filename: str, allowed_extensions: set[str]) -> bool:
    if "." not in filename:
        return False

    extension = filename.rsplit(".", 1)[1].lower()
    return extension in allowed_extensions