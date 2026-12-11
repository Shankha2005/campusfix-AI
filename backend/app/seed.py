from app.complaints.services import seed_complaint_categories
from app.departments.services import seed_departments
from app.hostels.services import seed_hostels
from app.roles.services import seed_default_roles


def seed_master_data() -> dict:
    roles = seed_default_roles()
    hostels = seed_hostels()
    departments = seed_departments()
    categories = seed_complaint_categories()

    return {
        "roles": [role.name for role in roles],
        "hostels": hostels,
        "departments": departments,
        "categories": categories,
    }