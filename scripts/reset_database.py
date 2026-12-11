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


def main():
    app = create_app(os.getenv("FLASK_ENV", "development"))

    with app.app_context():
        db.drop_all()
        db.create_all()
        seed_master_data()

    print("Database reset and seeded successfully.")


if __name__ == "__main__":
    main()