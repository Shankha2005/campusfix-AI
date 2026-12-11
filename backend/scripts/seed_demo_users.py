#!/usr/bin/env python
"""
Idempotent seed script to create 5 development demo accounts.

Run from the backend directory:
    python scripts/seed_demo_users.py

Or from project root:
    python -m backend.scripts.seed_demo_users
"""

import os
import sys

# Ensure we can import from app
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import create_app
from app.extensions import db
from app.auth.utils import hash_password
from app.users.models import User, StudentProfile, StaffProfile
from app.roles.models import Role


DEMO_USERS = [
    {
        "email": "admin@campusfix.ai",
        "password": "Admin@123",
        "name": "Super Admin",
        "role_name": "super_admin",
        "gender": "other",
        "phone": None,
        "staff_profile": None,
        "student_profile": None,
    },
    {
        "email": "warden@campusfix.ai",
        "password": "Warden@123",
        "name": "Hostel Warden",
        "role_name": "warden",
        "gender": "male",
        "phone": "9876543210",
        "staff_profile": {
            "staff_type": "warden",
            "secretary_type": None,
            "department_id": None,
            "allowed_hostel_gender": "all_access",
            "assigned_hostel_id": None,
            "is_available": True,
        },
        "student_profile": None,
    },
    {
        "email": "worker@campusfix.ai",
        "password": "Worker@123",
        "name": "Maintenance Worker",
        "role_name": "worker",
        "gender": "male",
        "phone": "9876543211",
        "staff_profile": {
            "staff_type": "worker",
            "secretary_type": None,
            "department_id": None,
            "allowed_hostel_gender": "all_access",
            "assigned_hostel_id": None,
            "is_available": True,
        },
        "student_profile": None,
    },
    {
        "email": "secretary@campusfix.ai",
        "password": "Secretary@123",
        "name": "SWB Secretary",
        "role_name": "secretary",
        "gender": "female",
        "phone": "9876543212",
        "staff_profile": {
            "staff_type": "secretary",
            "secretary_type": "swb",
            "department_id": None,
            "allowed_hostel_gender": None,
            "assigned_hostel_id": None,
            "is_available": True,
        },
        "student_profile": None,
    },
    {
        "email": "student@campusfix.ai",
        "password": "Student@123",
        "name": "Demo Student",
        "role_name": "student",
        "gender": "male",
        "phone": "9876543213",
        "staff_profile": None,
        "student_profile": {
            "roll_number": "2024CS001",
            "hostel_id": None,
            "block_id": None,
            "room_number": "101",
            "year": "2024",
            "department_name": "Computer Science",
        },
    },
]


def get_or_create_role(role_name: str) -> Role:
    """Get existing role or create it."""
    role = Role.query.filter_by(name=role_name).first()
    if role is None:
        role = Role(name=role_name, description=f"{role_name.replace('_', ' ').title()} role")
        db.session.add(role)
        db.session.flush()
    return role


def user_exists(email: str) -> bool:
    """Check if a user with the given email already exists."""
    return User.query.filter_by(email=email).first() is not None


def create_demo_users() -> int:
    """Create demo users if they don't exist. Returns count of newly created users."""
    created_count = 0

    for user_data in DEMO_USERS:
        email = user_data["email"]

        if user_exists(email):
            print(f"  ✓ Already exists: {email}")
            continue

        # Get or create the role
        role = get_or_create_role(user_data["role_name"])

        # Create the user
        user = User(
            name=user_data["name"],
            email=email,
            password_hash=hash_password(user_data["password"]),
            role_id=role.id,
            phone=user_data["phone"],
            gender=user_data["gender"],
            is_active=True,
        )
        db.session.add(user)
        db.session.flush()  # Get user.id

        # Create staff profile if needed
        if user_data["staff_profile"]:
            staff_data = user_data["staff_profile"]
            staff_profile = StaffProfile(
                user_id=user.id,
                staff_type=staff_data["staff_type"],
                secretary_type=staff_data["secretary_type"],
                department_id=staff_data["department_id"],
                allowed_hostel_gender=staff_data["allowed_hostel_gender"],
                assigned_hostel_id=staff_data["assigned_hostel_id"],
                is_available=staff_data["is_available"],
            )
            db.session.add(staff_profile)

        # Create student profile if needed
        if user_data["student_profile"]:
            student_data = user_data["student_profile"]
            student_profile = StudentProfile(
                user_id=user.id,
                roll_number=student_data["roll_number"],
                hostel_id=student_data["hostel_id"],
                block_id=student_data["block_id"],
                room_number=student_data["room_number"],
                year=student_data["year"],
                department_name=student_data["department_name"],
            )
            db.session.add(student_profile)

        created_count += 1
        print(f"  ✓ Created: {email} ({user_data['role_name']})")

    if created_count > 0:
        db.session.commit()
        print(f"\n✅ Successfully created {created_count} new demo user(s).")
    else:
        print("\n✅ All demo users already exist. No changes made.")

    return created_count


def main():
    """Main entry point."""
    # Create Flask app with development config
    app = create_app("development")

    with app.app_context():
        print("🌱 Seeding demo users...")
        create_demo_users()
        print("🌱 Done.")


if __name__ == "__main__":
    main()