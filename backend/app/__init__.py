from flask import Flask

from app.config import config_by_name
from app.extensions import db, migrate, jwt, cors
from app.common.errors import register_error_handlers
from app.routes import main_bp


def create_app(config_name: str = "development") -> Flask:
    """
    Flask application factory for CampusFix AI.
    """

    app = Flask(__name__)

    config_class = config_by_name.get(config_name, config_by_name["development"])
    app.config.from_object(config_class)

    register_extensions(app)
    register_blueprints(app)
    register_error_handlers(app)
    ensure_upload_folders(app)

    return app


def register_extensions(app: Flask) -> None:
    """Register Flask extensions."""
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    cors.init_app(app)


def register_blueprints(app: Flask) -> None:
    """Register application blueprints."""

    from app.auth.routes import auth_bp
    from app.users.routes import users_bp
    from app.roles.routes import roles_bp
    from app.hostels.routes import hostels_bp
    from app.departments.routes import departments_bp
    from app.complaints.routes import categories_bp, complaints_bp
    from app.notifications.routes import notifications_bp
    from app.assignments.routes import assignments_bp
    from app.ml_integration.routes import ml_bp
    from app.lost_found.routes import lost_found_bp
    from app.feedback.routes import feedback_bp
    from app.reports.routes import reports_bp
    from app.dashboard.routes import dashboard_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(users_bp)
    app.register_blueprint(roles_bp)
    app.register_blueprint(hostels_bp)
    app.register_blueprint(departments_bp)
    app.register_blueprint(categories_bp)
    app.register_blueprint(complaints_bp)
    app.register_blueprint(notifications_bp)
    app.register_blueprint(assignments_bp)
    app.register_blueprint(ml_bp)
    app.register_blueprint(lost_found_bp)
    app.register_blueprint(feedback_bp)
    app.register_blueprint(reports_bp)
    app.register_blueprint(dashboard_bp)


def ensure_upload_folders(app: Flask) -> None:
    """Create upload folders if they do not exist."""

    import os

    base_upload_folder = app.config.get("UPLOAD_FOLDER")

    if not base_upload_folder:
        return

    folders = [
        base_upload_folder,
        os.path.join(base_upload_folder, "complaint_images"),
        os.path.join(base_upload_folder, "resolved_images"),
        os.path.join(base_upload_folder, "lost_found_images"),
    ]

    for folder in folders:
        os.makedirs(folder, exist_ok=True)