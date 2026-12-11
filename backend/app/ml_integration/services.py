from app.common.errors import ValidationError
from app.common.validators import require_fields
from app.ml_integration.adapters import (
    classify_text,
    detect_duplicates,
    match_lost_found,
    route_issue,
    score_text_priority,
)


def classify_complaint_service(data: dict) -> dict:
    require_fields(data, ["text"])
    return classify_text(data["text"])


def priority_service(data: dict) -> dict:
    require_fields(data, ["text"])
    return score_text_priority(data)


def duplicate_service(data: dict) -> dict:
    require_fields(data, ["text"])

    existing = data.get("existing_complaints", [])

    if not isinstance(existing, list):
        raise ValidationError(message="existing_complaints must be a list")

    return detect_duplicates(data)


def route_service(data: dict) -> dict:
    require_fields(data, ["text"])
    return route_issue(data)


def lost_found_match_service(data: dict) -> dict:
    require_fields(data, ["new_item"])

    existing = data.get("existing_items", [])

    if not isinstance(existing, list):
        raise ValidationError(message="existing_items must be a list")

    return match_lost_found(data)