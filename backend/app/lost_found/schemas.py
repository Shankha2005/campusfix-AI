def serialize_user_basic(user):
    if not user:
        return None

    role_name = user.role.name if user.role else None

    return {
        "id": user.id,
        "name": user.name,
        "email": user.email,
        "role": role_name,
    }


def serialize_lost_found_item(item):
    return {
        "id": item.id,
        "user": serialize_user_basic(item.user),
        "item_type": item.item_type,
        "title": item.title,
        "description": item.description,
        "color": item.color,
        "location": item.location,
        "lost_or_found": item.lost_or_found,
        "image_path": item.image_path,
        "date_lost_or_found": item.date_lost_or_found.isoformat() if item.date_lost_or_found else None,
        "status": item.status,
        "matched_item_id": item.matched_item_id,
        "match_confidence": item.match_confidence,
        "created_at": item.created_at.isoformat() if item.created_at else None,
    }


def serialize_lost_found_detail(item):
    data = serialize_lost_found_item(item)

    data["matched_item"] = (
        serialize_lost_found_item(item.matched_item)
        if item.matched_item
        else None
    )

    data["claims"] = [
        serialize_claim(claim)
        for claim in item.claims
    ]

    return data


def serialize_claim(claim):
    return {
        "id": claim.id,
        "item_id": claim.item_id,
        "claimant": serialize_user_basic(claim.claimant),
        "claim_note": claim.claim_note,
        "status": claim.status,
        "reviewed_by": serialize_user_basic(claim.reviewer),
        "created_at": claim.created_at.isoformat() if claim.created_at else None,
        "updated_at": claim.updated_at.isoformat() if claim.updated_at else None,
    }