from ml.src.text_preprocessing import normalize_text


CRITICAL_KEYWORDS = {
    "electric spark",
    "spark",
    "exposed wire",
    "fire",
    "fire risk",
    "broken lock",
    "security threat",
    "water flooding",
    "flooding",
    "dangerous gym equipment",
    "serious safety",
    "emergency",
    "main gate issue",
}

HIGH_KEYWORDS = {
    "no water",
    "full block",
    "no electricity",
    "multiple rooms",
    "bus breakdown",
    "major leakage",
    "unsafe dark area",
    "broken main door",
    "repeated mess hygiene",
    "urgent",
}

MEDIUM_KEYWORDS = {
    "fan not working",
    "water cooler",
    "broken chair",
    "broken table",
    "dirty washroom",
    "gym equipment",
    "internet down",
    "not working",
}

LOW_KEYWORDS = {
    "minor cleaning",
    "paint",
    "slow internet",
    "suggestion",
    "small repair",
}


CATEGORY_BASE_SCORE = {
    "Security / Safety": 0.8,
    "Electricity": 0.7,
    "Water": 0.65,
    "Bus / Transport": 0.6,
    "Mess / Food": 0.5,
    "Gym / Sports Facility": 0.5,
    "Ground / Court Facility": 0.5,
    "Internet / Network": 0.45,
    "Furniture": 0.4,
    "Cleaning": 0.3,
    "Lost and Found": 0.25,
    "Other": 0.2,
}


def contains_any(text: str, keywords: set[str]) -> bool:
    return any(keyword in text for keyword in keywords)


def score_priority(
    text: str,
    category: str | None = None,
    gender_zone: str | None = None,
    duplicate_count: int = 0,
    affected_students_count: int = 1,
    has_image: bool = False,
    complaint_age_hours: int = 0,
) -> dict:
    cleaned_text = normalize_text(text)

    score = CATEGORY_BASE_SCORE.get(category or "Other", 0.35)

    if contains_any(cleaned_text, CRITICAL_KEYWORDS):
        score = max(score, 0.95)

    elif contains_any(cleaned_text, HIGH_KEYWORDS):
        score = max(score, 0.78)

    elif contains_any(cleaned_text, MEDIUM_KEYWORDS):
        score = max(score, 0.52)

    elif contains_any(cleaned_text, LOW_KEYWORDS):
        score = max(score, 0.25)

    if gender_zone == "girls" and category in {"Security / Safety", "Electricity", "Water"}:
        score += 0.08

    if duplicate_count >= 5:
        score += 0.08
    elif duplicate_count >= 2:
        score += 0.04

    if affected_students_count >= 20:
        score += 0.12
    elif affected_students_count >= 5:
        score += 0.06

    if has_image:
        score += 0.03

    if complaint_age_hours >= 48:
        score += 0.05
    elif complaint_age_hours >= 24:
        score += 0.03

    score = min(score, 1.0)

    if score >= 0.85:
        priority = "Critical"
    elif score >= 0.65:
        priority = "High"
    elif score >= 0.4:
        priority = "Medium"
    else:
        priority = "Low"

    return {
        "priority": priority,
        "priority_score": round(score, 2),
    }