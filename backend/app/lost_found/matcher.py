from app.ml_integration.adapters import match_lost_found


def build_item_payload(item):
    return {
        "id": item.id,
        "item_type": item.item_type,
        "title": item.title,
        "description": item.description,
        "color": item.color,
        "location": item.location,
        "lost_or_found": item.lost_or_found,
    }


def find_possible_matches(new_item, candidate_items, threshold: float = 0.45) -> dict:
    """
    Match a newly submitted lost item against found items,
    or a newly submitted found item against lost items.
    """

    new_item_payload = build_item_payload(new_item)
    candidate_payloads = [build_item_payload(item) for item in candidate_items]

    return match_lost_found(
        {
            "new_item": new_item_payload,
            "existing_items": candidate_payloads,
            "threshold": threshold,
        }
    )