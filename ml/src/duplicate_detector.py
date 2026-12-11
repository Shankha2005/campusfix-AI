from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from ml.src.text_preprocessing import normalize_text


def find_duplicate_complaints(
    new_text: str,
    existing_complaints: list[dict],
    threshold: float = 0.75,
) -> dict:
    """
    Compare new complaint text with existing complaint texts.

    existing_complaints format:
    [
        {"id": 1, "title": "...", "description": "..."},
        ...
    ]
    """

    if not existing_complaints:
        return {
            "is_duplicate": False,
            "matches": [],
            "best_match": None,
        }

    documents = [
        normalize_text(new_text),
    ]

    for complaint in existing_complaints:
        combined_text = f"{complaint.get('title', '')} {complaint.get('description', '')}"
        documents.append(normalize_text(combined_text))

    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(documents)

    similarities = cosine_similarity(vectors[0:1], vectors[1:]).flatten()

    matches = []

    for index, similarity in enumerate(similarities):
        if similarity >= threshold:
            complaint = existing_complaints[index]

            matches.append(
                {
                    "complaint_id": complaint.get("id"),
                    "title": complaint.get("title"),
                    "similarity": round(float(similarity), 2),
                }
            )

    matches = sorted(matches, key=lambda item: item["similarity"], reverse=True)

    return {
        "is_duplicate": len(matches) > 0,
        "matches": matches,
        "best_match": matches[0] if matches else None,
    }