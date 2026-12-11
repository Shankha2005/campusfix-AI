from flask import Blueprint
from flask_jwt_extended import jwt_required

from app.common.response import success_response
from app.notifications.services import (
    get_current_user_notifications,
    mark_all_notifications_as_read,
    mark_notification_as_read,
)

notifications_bp = Blueprint("notifications", __name__, url_prefix="/api/notifications")
@notifications_bp.get("")
@jwt_required()
def list_notifications():
    notifications = get_current_user_notifications()

    return success_response(
        message="Notifications fetched successfully",
        data=notifications,
        status_code=200,
    )

@notifications_bp.put("/<int:notification_id>/read")
@jwt_required()
def mark_read(notification_id):
    notification = mark_notification_as_read(notification_id)

    return success_response(
        message="Notification marked as read",
        data=notification,
        status_code=200,
    )

@notifications_bp.put("/read-all")
@jwt_required()
def mark_all_read():
    notifications = mark_all_notifications_as_read()

    return success_response(
        message="All notifications marked as read",
        data=notifications,
        status_code=200,
    )