import os
import sys


CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(CURRENT_DIR)
BACKEND_DIR = os.path.join(PROJECT_ROOT, "backend")

if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app import create_app
from app.auth.services import get_or_create_role
from app.auth.utils import hash_password
from app.common.constants import Roles, WorkerAccessType
from app.extensions import db
from app.users.models import StaffProfile, StudentProfile, User


TEST_USERS = [
    {
        "name": "Student Demo",
        "email": "student@campusfix.ai",
        "password": "password123",
        "role": Roles.STUDENT,
        "profile": {
            "roll_number": "BTECH001",
            "department_name": "Metallurgical and Materials Engineering",
            "room_number": "101",
            "year": "2nd Year",
        },
    },
    {
        "name": "Warden Demo",
        "email": "warden@campusfix.ai",
        "password": "password123",
        "role": Roles.WARDEN,
        "profile": {
            "staff_type": Roles.WARDEN,
            "allowed_hostel_gender": WorkerAccessType.ALL,
        },
    },
    {
        "name": "Worker Boys",
        "email": "worker.boys@campusfix.ai",
        "password": "password123",
        "role": Roles.WORKER,
        "profile": {
            "staff_type": Roles.WORKER,
            "allowed_hostel_gender": WorkerAccessType.BOYS_HOSTEL,
        },
    },
    {
        "name": "Worker Girls",
        "email": "worker.girls@campusfix.ai",
        "password": "password123",
        "role": Roles.WORKER,
        "profile": {
            "staff_type": Roles.WORKER,
            "allowed_hostel_gender": WorkerAccessType.GIRLS_HOSTEL,
        },
    },
    {
        "name": "Secretary Demo",
        "email": "secretary@campusfix.ai",
        "password": "password123",
        "role": Roles.SECRETARY,
        "profile": {
            "staff_type": Roles.SECRETARY,
            "allowed_hostel_gender": WorkerAccessType.ALL,
        },
    },
    {
        "name": "Admin Demo",
        "email": "admin@campusfix.ai",
        "password": "password123",
        "role": Roles.SUPER_ADMIN,
        "profile": {
            "staff_type": Roles.SUPER_ADMIN,
            "allowed_hostel_gender": WorkerAccessType.ALL,
        },
    },
]


def create_user(user_data):
    existing = User.query.filter_by(email=user_data["email"]).first()

    if existing:
        return existing

    role = get_or_create_role(user_data["role"])

    user = User(
        name=user_data["name"],
        email=user_data["email"],
        password_hash=hash_password(user_data["password"]),
        role_id=role.id,
        is_active=True,
    )

    db.session.add(user)
    db.session.flush()

    if user_data["role"] == Roles.STUDENT:
        profile = StudentProfile(
            user_id=user.id,
            **user_data["profile"],
        )
    else:
        profile = StaffProfile(
            user_id=user.id,
            **user_data["profile"],
        )

    db.session.add(profile)
    return user


def main():
    app = create_app(os.getenv("FLASK_ENV", "development"))

    with app.app_context():
        db.create_all()

        for user_data in TEST_USERS:
            create_user(user_data)

        db.session.commit()

    print("Demo users created successfully.")
    print("")
    print("Login credentials:")
    print("student@campusfix.ai / password123")
    print("warden@campusfix.ai / password123")
    print("worker.boys@campusfix.ai / password123")
    print("worker.girls@campusfix.ai / password123")
    print("secretary@campusfix.ai / password123")
    print("admin@campusfix.ai / password123")


if __name__ == "__main__":
    main()