import os

import joblib

from ml.src.text_preprocessing import normalize_text


ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
MODELS_DIR = os.path.join(ROOT_DIR, "ml", "models")

CATEGORY_MODEL_PATH = os.path.join(MODELS_DIR, "category_classifier.pkl")
VECTORIZER_PATH = os.path.join(MODELS_DIR, "vectorizer.pkl")


CATEGORY_KEYWORDS = {
    "Electricity": [
        "fan",
        "light",
        "switch",
        "socket",
        "spark",
        "power",
        "electric",
        "wire",
        "current",
    ],
    "Water": [
        "water",
        "cooler",
        "tap",
        "leakage",
        "leak",
        "bathroom water",
        "drinking water",
    ],
    "Furniture": [
        "bed",
        "chair",
        "table",
        "cupboard",
        "door",
        "window",
        "furniture",
    ],
    "Cleaning": [
        "clean",
        "cleaning",
        "garbage",
        "dirty",
        "dust",
        "corridor",
        "waste",
    ],
    "Washroom": [
        "washroom",
        "toilet",
        "bathroom",
        "flush",
        "basin",
    ],
    "Laundry": [
        "laundry",
        "washing machine",
        "clothes",
        "missing laundry",
    ],
    "Mess / Food": [
        "mess",
        "food",
        "hygiene",
        "menu",
        "meal",
        "billing",
        "breakfast",
        "lunch",
        "dinner",
    ],
    "Internet / Network": [
        "wifi",
        "wi-fi",
        "internet",
        "network",
        "lan",
        "speed",
        "router",
    ],
    "Bus / Transport": [
        "bus",
        "transport",
        "shuttle",
        "driver",
        "route",
        "late",
        "breakdown",
    ],
    "Lost and Found": [
        "lost",
        "found",
        "missing",
        "wallet",
        "id card",
        "charger",
        "phone",
        "bag",
    ],
    "Gym / Sports Facility": [
        "gym",
        "treadmill",
        "dumbbell",
        "equipment",
        "sports",
        "gymkhana",
    ],
    "Ground / Court Facility": [
        "ground",
        "court",
        "badminton",
        "basketball",
        "football",
        "cricket",
        "booking",
    ],
    "Security / Safety": [
        "security",
        "safe",
        "unsafe",
        "lock",
        "suspicious",
        "threat",
        "emergency",
        "dark",
    ],
    "Official Hostel Request": [
        "permission",
        "hostel pass",
        "room change",
        "formal request",
        "warden request",
        "certificate",
    ],
    "Noise Complaint": [
        "noise",
        "loud",
        "disturbance",
        "speaker",
        "shouting",
    ],
}


def load_model_and_vectorizer():
    if not os.path.exists(CATEGORY_MODEL_PATH) or not os.path.exists(VECTORIZER_PATH):
        return None, None

    model = joblib.load(CATEGORY_MODEL_PATH)
    vectorizer = joblib.load(VECTORIZER_PATH)

    return model, vectorizer


def rule_based_category(text: str) -> dict:
    cleaned_text = normalize_text(text)

    best_category = "Other"
    best_score = 0

    for category, keywords in CATEGORY_KEYWORDS.items():
        score = 0

        for keyword in keywords:
            if keyword.lower() in cleaned_text:
                score += 1

        if score > best_score:
            best_score = score
            best_category = category

    confidence = min(0.95, 0.35 + (best_score * 0.15)) if best_score else 0.3

    return {
        "category": best_category,
        "confidence": round(confidence, 2),
        "method": "rule_based",
    }


def predict_category(text: str) -> dict:
    """
    Predict complaint category.

    Uses trained model if available, otherwise falls back to rule-based logic.
    """

    model, vectorizer = load_model_and_vectorizer()

    if model and vectorizer:
        cleaned_text = normalize_text(text)
        vector = vectorizer.transform([cleaned_text])
        predicted_category = model.predict(vector)[0]

        confidence = None
        if hasattr(model, "predict_proba"):
            confidence = float(model.predict_proba(vector).max())

        return {
            "category": predicted_category,
            "confidence": round(confidence or 0.75, 2),
            "method": "model",
        }

    return rule_based_category(text)