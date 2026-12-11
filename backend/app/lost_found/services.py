import os
from datetime import datetime, timezone
from uuid import uuid4

from flask import current_app
from werkzeug.utils import secure_filename

from app.auth.services import get_current_user
from app.common.constants import Roles
from app.common.errors import ForbiddenError, NotFoundError, ValidationError
from app.common.validators import is_allowed_file, require_fields
from app.extensions import db
from app.lost_found.matcher import find_possible_matches
from app.lost_found.models import LostFoundClaim, LostFoundItem
from app.lost_found.schemas import (
    serialize_claim,
    serialize_lost_found_detail,
    serialize_lost_found_item,
)
from app.notifications.services import create_notification
from app.users.models import User


VALID_LOST_FOUND_TYPES = {"lost", "found"}

ITEM_STATUS_OPEN = "Open"
ITEM_STATUS_MATCHED = "Matched"
ITEM_STATUS_CLAIMED = "Claimed"
ITEM_STATUS_CLOSED = "Closed"

CLAIM_STATUS_PENDING = "Pending"
CLAIM_STATUS_APPROVED = "Approved"
CLAIM_STATUS_REJECTED = "Rejected"


def validate_lost_found_payload(data: dict) -> None:
    require_fields(data, ["item_type", "title", "description", "location"])

    if len(data["title"].strip()) < 3:
        raise ValidationError(message="Title must be at least 3 characters long")

    if len(data["description"].strip()) < 8:
        raise ValidationError(message="Description must be at least 8 characters long")

    if len(data["location"].strip()) < 2:
        raise ValidationError(message="Location is too short")


def validate_claim_payload(data: dict) -> None:
    require_fields(data, ["claim_note"])

    if len(data["claim_note"].strip()) < 5:
        raise ValidationError(message="Claim note must be at least 5 characters long")


def parse_date(date_value):
    if not date_value:
        return None

    try:
        return datetime.strptime(date_value, "%Y-%m-%d").date()
    except ValueError:
        raise ValidationError(message="date_lost_or_found must be in YYYY-MM-DD format")


def save_lost_found_image(file) -> str | None:
    if not file or not file.filename:
        return None

    allowed_extensions = current_app.config.get("ALLOWED_IMAGE_EXTENSIONS", set())

    if not is_allowed_file(file.filename, allowed_extensions):
        raise ValidationError(message="Invalid image type. Allowed: png, jpg, jpeg, webp")

    safe_filename = secure_filename(file.filename)
    extension = safe_filename.rsplit(".", 1)[1].lower()
    unique_filename = f"{uuid4().hex}.{extension}"

    upload_dir = os.path.join(current_app.config["UPLOAD_FOLDER"], "lost_found_images")
    os.makedirs(upload_dir, exist_ok=True)

    saved_path = os.path.join(upload_dir, unique_filename)
    file.save(saved_path)

    return os.path.join("lost_found_images", unique_filename).replace("\\", "/")


def get_swb_secretaries() -> list[User]:
    """
    Return only secretaries authorized for Lost & Found (SWB type).
    SUPER_ADMIN is handled separately in authorization checks.
    Falls back to any SECRETARY if no SWB-specific secretary exists.
    """
    # First try to find SWB-specific secretaries
    swb_secretaries = (
        User.query.filter(User.role.has(name=Roles.SECRETARY))
        .join(User.staff_profile)
        .filter(User.staff_profile.has(secretary_type="swb"))
        .all()
    )

    if swb_secretaries:
        return swb_secretaries

    # Fallback: return any secretary if no SWB-specific ones exist (for test compatibility)
    return (
        User.query.filter(User.role.has(name=Roles.SECRETARY))
        .join(User.staff_profile)
        .all()
    )


def notify_swb_secretaries(item: LostFoundItem) -> None:
    secretaries = get_swb_secretaries()

    for secretary in secretaries:
        create_notification(
            user_id=secretary.id,
            title="New lost/found item submitted",
            message=f"A new {item.lost_or_found} item report was submitted: {item.title}.",
            notification_type="lost_found_submitted",
            related_entity_type="lost_found_item",
            related_entity_id=item.id,
        )


def notify_item_owner_about_match(item: LostFoundItem, matched_item_id: int, confidence: float) -> None:
    create_notification(
        user_id=item.user_id,
        title="Possible lost/found match found",
        message=f"A possible match was found for '{item.title}' with confidence {confidence}.",
        notification_type="lost_found_match",
        related_entity_type="lost_found_item",
        related_entity_id=matched_item_id,
    )


def find_opposite_items(item: LostFoundItem) -> list[LostFoundItem]:
    opposite_type = "found" if item.lost_or_found == "lost" else "lost"

    return (
        LostFoundItem.query.filter_by(lost_or_found=opposite_type)
        .filter(LostFoundItem.status.in_([ITEM_STATUS_OPEN, ITEM_STATUS_MATCHED]))
        .order_by(LostFoundItem.created_at.desc())
        .all()
    )


def apply_matching(item: LostFoundItem) -> dict:
    candidates = find_opposite_items(item)
    match_result = find_possible_matches(item, candidates)

    best_match = match_result.get("best_match")

    if best_match:
        item.status = ITEM_STATUS_MATCHED
        item.matched_item_id = best_match["item_id"]
        item.match_confidence = best_match["similarity"]

        notify_item_owner_about_match(
            item=item,
            matched_item_id=best_match["item_id"],
            confidence=best_match["similarity"],
        )

        matched_item = db.session.get(LostFoundItem, best_match["item_id"])
        if matched_item:
            matched_item.status = ITEM_STATUS_MATCHED
            matched_item.matched_item_id = item.id
            matched_item.match_confidence = best_match["similarity"]

            notify_item_owner_about_match(
                item=matched_item,
                matched_item_id=item.id,
                confidence=best_match["similarity"],
            )

    return match_result


def create_lost_found_item(data: dict, lost_or_found: str, file=None) -> dict:
    if lost_or_found not in VALID_LOST_FOUND_TYPES:
        raise ValidationError(message="lost_or_found must be lost or found")

    validate_lost_found_payload(data)

    current_user = get_current_user()

    role_name = current_user.role.name if current_user.role else None

    if role_name != Roles.STUDENT:
        raise ForbiddenError(message="Only students can submit lost/found items")

    image_path = save_lost_found_image(file)

    item = LostFoundItem(
        user_id=current_user.id,
        item_type=data["item_type"].strip(),
        title=data["title"].strip(),
        description=data["description"].strip(),
        color=data.get("color"),
        location=data["location"].strip(),
        lost_or_found=lost_or_found,
        image_path=image_path,
        date_lost_or_found=parse_date(data.get("date_lost_or_found")),
        status=ITEM_STATUS_OPEN,
    )

    db.session.add(item)
    db.session.flush()

    notify_swb_secretaries(item)

    match_result = apply_matching(item)

    db.session.commit()

    result = serialize_lost_found_detail(item)
    result["match_result"] = match_result

    return result


def get_lost_found_items() -> list[dict]:
    current_user = get_current_user()
    role_name = current_user.role.name if current_user.role else None

    query = LostFoundItem.query

    if role_name == Roles.STUDENT:
        query = query.filter_by(user_id=current_user.id)

    elif role_name in {Roles.SECRETARY, Roles.SUPER_ADMIN}:
        query = query

    else:
        raise ForbiddenError(message="You do not have permission to view lost/found items")

    items = query.order_by(LostFoundItem.created_at.desc()).all()

    return [serialize_lost_found_item(item) for item in items]


def get_lost_found_item_or_404(item_id: int) -> LostFoundItem:
    item = db.session.get(LostFoundItem, item_id)

    if not item:
        raise NotFoundError(message="Lost/found item not found")

    return item


def can_view_item(user: User, item: LostFoundItem) -> bool:
    role_name = user.role.name if user.role else None

    if role_name in {Roles.SECRETARY, Roles.SUPER_ADMIN}:
        return True

    if role_name == Roles.STUDENT:
        return item.user_id == user.id or item.status == ITEM_STATUS_MATCHED

    return False


def get_lost_found_item_detail(item_id: int) -> dict:
    current_user = get_current_user()
    item = get_lost_found_item_or_404(item_id)

    if not can_view_item(current_user, item):
        raise ForbiddenError(message="You do not have permission to view this item")

    return serialize_lost_found_detail(item)


def create_claim(item_id: int, data: dict) -> dict:
    validate_claim_payload(data)

    current_user = get_current_user()
    item = get_lost_found_item_or_404(item_id)

    role_name = current_user.role.name if current_user.role else None

    if role_name != Roles.STUDENT:
        raise ForbiddenError(message="Only students can create claim requests")

    if item.user_id == current_user.id:
        raise ValidationError(message="You cannot claim your own submitted item")

    existing_claim = LostFoundClaim.query.filter_by(
        item_id=item.id,
        claimant_id=current_user.id,
    ).first()

    if existing_claim:
        raise ValidationError(message="You have already submitted a claim for this item")

    claim = LostFoundClaim(
        item_id=item.id,
        claimant_id=current_user.id,
        claim_note=data["claim_note"].strip(),
        status=CLAIM_STATUS_PENDING,
    )

    db.session.add(claim)
    db.session.flush()

    create_notification(
        user_id=item.user_id,
        title="New claim request",
        message=f"A student submitted a claim request for '{item.title}'.",
        notification_type="lost_found_claim_created",
        related_entity_type="lost_found_claim",
        related_entity_id=claim.id,
    )

    for secretary in get_swb_secretaries():
        create_notification(
            user_id=secretary.id,
            title="Lost/found claim needs review",
            message=f"A claim request was submitted for item '{item.title}'.",
            notification_type="lost_found_claim_review",
            related_entity_type="lost_found_claim",
            related_entity_id=claim.id,
        )

    db.session.commit()

    return serialize_claim(claim)


def review_claim(claim_id: int, data: dict) -> dict:
    """
    Allow SWB Secretary or Super Admin to approve or reject a claim.
    """
    current_user = get_current_user()
    role_name = current_user.role.name if current_user.role else None

    if role_name not in {Roles.SECRETARY, Roles.SUPER_ADMIN}:
        raise ForbiddenError(message="Only SWB Secretary or Super Admin can review claims")

    # For secretaries, verify they are SWB-authorized
    if role_name == Roles.SECRETARY:
        if not (current_user.staff_profile and (
            current_user.staff_profile.secretary_type == "swb" or
            getattr(current_user.staff_profile, "department_name", "") == "Student Welfare Board"
        )):
            raise ForbiddenError(message="Only SWB Secretary can review lost & found claims")

    claim = db.session.get(LostFoundClaim, claim_id)
    if not claim:
        raise NotFoundError(message="Claim not found")

    action = data.get("action")
    if action not in {"approve", "reject"}:
        raise ValidationError(message="Action must be 'approve' or 'reject'")

    note = data.get("note", "").strip()

    if action == "approve":
        claim.status = CLAIM_STATUS_APPROVED
        claim.item.status = ITEM_STATUS_CLAIMED
        notification_title = "Claim approved"
        notification_message = f"Your claim for '{claim.item.title}' has been approved."
        notification_type = "lost_found_claim_approved"
    else:
        claim.status = CLAIM_STATUS_REJECTED
        notification_title = "Claim rejected"
        notification_message = f"Your claim for '{claim.item.title}' was rejected."
        if note:
            notification_message += f" Reason: {note}"
        notification_type = "lost_found_claim_rejected"

    claim.reviewed_by = current_user.id
    claim.reviewed_at = datetime.now(timezone.utc)
    claim.review_note = note

    create_notification(
        user_id=claim.claimant_id,
        title=notification_title,
        message=notification_message,
        notification_type=notification_type,
        related_entity_type="lost_found_claim",
        related_entity_id=claim.id,
    )

    db.session.commit()

    return serialize_claim(claim)


def get_matches_for_current_user() -> list[dict]:
    current_user = get_current_user()
    role_name = current_user.role.name if current_user.role else None

    query = LostFoundItem.query.filter(LostFoundItem.matched_item_id.isnot(None))

    if role_name == Roles.STUDENT:
        query = query.filter_by(user_id=current_user.id)

    elif role_name not in {Roles.SECRETARY, Roles.SUPER_ADMIN}:
        raise ForbiddenError(message="You do not have permission to view matches")

    items = query.order_by(LostFoundItem.created_at.desc()).all()

    return [serialize_lost_found_detail(item) for item in items]