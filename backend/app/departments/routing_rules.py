DEPARTMENT_SEED_DATA = [
    {
        "name": "Hostel Maintenance",
        "department_type": "hostel_maintenance",
        "description": "Handles hostel maintenance issues such as electricity, water, cleaning, furniture, and washroom repairs.",
    },
    {
        "name": "Warden Office",
        "department_type": "warden_office",
        "description": "Handles hostel administration, official hostel requests, room permissions, and hostel passes.",
    },
    {
        "name": "SWB / Lost and Found",
        "department_type": "student_welfare",
        "description": "Handles lost and found cases and selected student welfare issues.",
    },
    {
        "name": "Sports Office",
        "department_type": "sports",
        "description": "Handles gymkhana, sports equipment, gym, ground, and court facility issues.",
    },
    {
        "name": "Transport Office",
        "department_type": "transport",
        "description": "Handles bus, shuttle, and campus transport issues.",
    },
    {
        "name": "Mess Committee",
        "department_type": "mess",
        "description": "Handles mess food, hygiene, timing, billing, and menu complaints.",
    },
    {
        "name": "Network Support",
        "department_type": "network",
        "description": "Handles internet, Wi-Fi, LAN, and network support issues.",
    },
    {
        "name": "Security Office",
        "department_type": "security",
        "description": "Handles safety, security, suspicious activity, lighting, and emergency issues.",
    },
    {
        "name": "Super Admin Office",
        "department_type": "admin",
        "description": "Handles global system administration and unresolved campus-level routing.",
    },
]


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


HOSTEL_MAINTENANCE_CATEGORIES = {
    "Hostel Maintenance",
    "Water",
    "Electricity",
    "Furniture",
    "Laundry",
    "Cleaning",
    "Washroom",
}


OFFICIAL_HOSTEL_REQUEST_CATEGORIES = {
    "Hostel Administration",
    "Official Hostel Request",
    "Room Permission / Hostel Pass",
}


SPORTS_CATEGORIES = {
    "Gym / Sports Facility",
    "Ground / Court Facility",
    "Sports Equipment Issue",
    "Gymkhana Issue",
}


def get_department_name_for_category(category_name: str | None) -> str | None:
    if not category_name:
        return None

    return CATEGORY_TO_DEPARTMENT.get(category_name)


def is_hostel_maintenance_category(category_name: str | None) -> bool:
    return category_name in HOSTEL_MAINTENANCE_CATEGORIES


def is_official_hostel_request_category(category_name: str | None) -> bool:
    return category_name in OFFICIAL_HOSTEL_REQUEST_CATEGORIES


def is_sports_category(category_name: str | None) -> bool:
    return category_name in SPORTS_CATEGORIES