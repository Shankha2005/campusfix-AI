from flask import Blueprint
from app.common.response import success_response

main_bp = Blueprint("main", __name__, url_prefix="/api")

@main_bp.get("/health")
def health_check():
    return success_response(
        message="CampusFix AI backend is running",
        data={"service": "campusfix-ai-backend","status": "healthy",},
        status_code=200,
    )