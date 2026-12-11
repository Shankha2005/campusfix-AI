import os
import sys


CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(CURRENT_DIR)
BACKEND_DIR = os.path.join(PROJECT_ROOT, "backend")

if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app import create_app
from app.extensions import db
from app.seed import seed_master_data
from app.users.models import StaffProfile, User
from app.common.constants import Roles


def main():
    app = create_app(os.getenv("FLASK_ENV", "development"))

    with app.app_context():
        result = seed_master_data()

        # Ensure SWB Secretary demo profile has secretary_type='swb'
        swb_secretary = (
            User.query.join(StaffProfile)
            .filter(User.role.has(name=Roles.SECRETARY))
            .filter(StaffProfile.secretary_type == "swb")
            .first()
        )
        if not swb_secretary:
            # Check if any secretary exists without secretary_type set
            any_secretary = (
                User.query.join(StaffProfile)
                .filter(User.role.has(name=Roles.SECRETARY))
                .first()
            )
            if any_secretary and any_secretary.staff_profile:
                any_secretary.staff_profile.secretary_type = "swb"
                db.session.commit()

    print("CampusFix AI seed data created successfully.")
    print(f"Roles: {len(result['roles'])}")
    print(f"Hostels: {len(result['hostels'])}")
    print(f"Departments: {len(result['departments'])}")
    print(f"Categories: {len(result['categories'])}")


if __name__ == "__main__":
    main()