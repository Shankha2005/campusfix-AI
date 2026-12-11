import os
import sys


CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))

BACKEND_DIR = os.path.abspath(os.path.join(CURRENT_DIR, "..", ".."))
PROJECT_ROOT = os.path.abspath(os.path.join(BACKEND_DIR, ".."))

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)


from ml.src.duplicate_detector import find_duplicate_complaints
from ml.src.lost_found_matcher import match_lost_found_item
from ml.src.predict_category import predict_category
from ml.src.priority_scoring import score_priority
from ml.src.routing_engine import recommend_route


def classify_text(text: str) -> dict:
    return predict_category(text)


def score_text_priority(data: dict) -> dict:
    return score_priority(
        text=data.get("text", ""),
        category=data.get("category"),
        gender_zone=data.get("gender_zone"),
        duplicate_count=int(data.get("duplicate_count", 0)),
        affected_students_count=int(data.get("affected_students_count", 1)),
        has_image=bool(data.get("has_image", False)),
        complaint_age_hours=int(data.get("complaint_age_hours", 0)),
    )


def detect_duplicates(data: dict) -> dict:
    return find_duplicate_complaints(
        new_text=data.get("text", ""),
        existing_complaints=data.get("existing_complaints", []),
        threshold=float(data.get("threshold", 0.75)),
    )


def route_issue(data: dict) -> dict:
    return recommend_route(
        text=data.get("text", ""),
        issue_type=data.get("issue_type"),
        category=data.get("category"),
        gender_zone=data.get("gender_zone"),
    )


def match_lost_found(data: dict) -> dict:
    return match_lost_found_item(
        new_item=data.get("new_item", {}),
        existing_items=data.get("existing_items", []),
        threshold=float(data.get("threshold", 0.55)),
    )