from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from ml.src.text_preprocessing import normalize_text


def build_item_text(item: dict) -> str:
    fields = [
        item.get("item_type", ""),
        item.get("title", ""),
        item.get("description", ""),
        item.get("color", ""),
        item.get("location", ""),
    ]

    return normalize_text(" ".join(fields))


def match_lost_found_item(
    new_item: dict,
    existing_items: list[dict],
    threshold: float = 0.55,
) -> dict:
    """
    Match a lost item with found items, or a found item with lost items.
    """

    if not existing_items:
        return {
            "has_matches": False,
            "matches": [],
            "best_match": None,
        }

    documents = [build_item_text(new_item)]

    for item in existing_items:
        documents.append(build_item_text(item))

    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(documents)

    similarities = cosine_similarity(vectors[0:1], vectors[1:]).flatten()

    matches = []

    for index, similarity in enumerate(similarities):
        if similarity >= threshold:
            item = existing_items[index]

            matches.append(
                {
                    "item_id": item.get("id"),
                    "title": item.get("title"),
                    "lost_or_found": item.get("lost_or_found"),
                    "similarity": round(float(similarity), 2),
                    "location": item.get("location"),
                    "color": item.get("color"),
                }
            )

    matches = sorted(matches, key=lambda item: item["similarity"], reverse=True)

    return {
        "has_matches": len(matches) > 0,
        "matches": matches,
        "best_match": matches[0] if matches else None,
    }