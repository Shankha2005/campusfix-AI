from ml.src.predict_category import predict_category
from ml.src.priority_scoring import score_priority


CATEGORY_TO_DEPARTMENT = {
    "Hostel Maintenance": "Hostel Maintenance",
    "Water": "Hostel Maintenance",
    "Electricity": "Hostel Maintenance",
    "Furniture": "Hostel Maintenance",
    "Laundry": "Hostel Maintenance",
    "Cleaning": "Hostel Maintenance",
    "Washroom": "Hostel Maintenance",
    "Hostel Administration": "Warden Office",
    "Official Hostel Request": "Warden Office",
    "Room Permission / Hostel Pass": "Warden Office",
    "Lost and Found": "SWB / Lost and Found",
    "Gym / Sports Facility": "Sports Office",
    "Ground / Court Facility": "Sports Office",
    "Sports Equipment Issue": "Sports Office",
    "Gymkhana Issue": "Sports Office",
    "Bus / Transport": "Transport Office",
    "Mess / Food": "Mess Committee",
    "Internet / Network": "Network Support",
    "Security / Safety": "Security Office",
    "Noise Complaint": "Security Office",
    "General Campus Issue": "Super Admin Office",
    "Other": "Super Admin Office",
}


ISSUE_TYPE_DEFAULT_DEPARTMENT = {
    "hostel": "Warden Office",
    "sports": "Sports Office",
    "lost_found": "SWB / Lost and Found",
    "mess": "Mess Committee",
    "transport": "Transport Office",
    "network": "Network Support",
    "security": "Security Office",
    "general": "Super Admin Office",
}


def recommend_route(
    text: str,
    issue_type: str | None = None,
    category: str | None = None,
    gender_zone: str | None = None,
) -> dict:
    if category:
        predicted_category = category
        confidence = 0.85
        method = "provided_category"
    else:
        prediction = predict_category(text)
        predicted_category = prediction["category"]
        confidence = prediction["confidence"]
        method = prediction["method"]

    department = CATEGORY_TO_DEPARTMENT.get(predicted_category)

    if not department and issue_type:
        department = ISSUE_TYPE_DEFAULT_DEPARTMENT.get(issue_type)

    if not department:
        department = "Super Admin Office"

    recommended_handler = "department_admin"

    if department == "Hostel Maintenance":
        recommended_handler = "warden_or_worker"

    if department == "Warden Office":
        recommended_handler = "warden"

    if department == "Sports Office":
        recommended_handler = "sports_secretary"

    if department == "SWB / Lost and Found":
        recommended_handler = "swb_secretary"

    if department == "Security Office":
        recommended_handler = "security_office"

    priority = score_priority(
        text=text,
        category=predicted_category,
        gender_zone=gender_zone,
    )

    gender_sensitive_note = None

    if gender_zone == "girls":
        gender_sensitive_note = "Route only to girls-hostel warden or girls_hostel/all access worker."

    elif gender_zone == "boys":
        gender_sensitive_note = "Route only to boys_hostel/all access worker."

    return {
        "issue_type": issue_type,
        "category": predicted_category,
        "category_confidence": confidence,
        "classification_method": method,
        "department": department,
        "recommended_handler": recommended_handler,
        "priority": priority["priority"],
        "priority_score": priority["priority_score"],
        "gender_zone": gender_zone,
        "gender_sensitive_note": gender_sensitive_note,
    }