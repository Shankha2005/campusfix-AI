from app.auth.services import get_current_user
from app.common.errors import ForbiddenError, NotFoundError
from app.extensions import db
from app.notifications.models import Notification

def serialize_notification(notification: Notification) -> dict:
    return {
        "id": notification.id,
        "user_id": notification.user_id,
        "title": notification.title,
        "message": notification.message,
        "notification_type": notification.notification_type,
        "related_entity_type": notification.related_entity_type,
        "related_entity_id": notification.related_entity_id,
        "is_read": notification.is_read,
        "created_at": notification.created_at.isoformat() if notification.created_at else None,
    }

def create_notification(
    user_id: int,
    title: str,
    message: str,
    notification_type: str = "general",
    related_entity_type: str | None = None,
    related_entity_id: int | None = None,
) -> Notification:
    notification = Notification(
        user_id=user_id,
        title=title,
        message=message,
        notification_type=notification_type,
        related_entity_type=related_entity_type,
        related_entity_id=related_entity_id,
    )

    db.session.add(notification)
    return notification


def get_current_user_notifications() -> list[dict]:
    current_user = get_current_user()

    notifications = (
        Notification.query.filter_by(user_id=current_user.id)
        .order_by(Notification.created_at.desc())
        .all()
    )

    return [serialize_notification(notification) for notification in notifications]


def mark_notification_as_read(notification_id: int) -> dict:
    current_user = get_current_user()

    notification = db.session.get(Notification, notification_id)

    if not notification:
        raise NotFoundError(message="Notification not found")

    if notification.user_id != current_user.id:
        raise ForbiddenError(message="You cannot update this notification")

    notification.is_read = True
    db.session.commit()

    return serialize_notification(notification)


def mark_all_notifications_as_read() -> list[dict]:
    current_user = get_current_user()

    notifications = Notification.query.filter_by(user_id=current_user.id).all()

    for notification in notifications:
        notification.is_read = True

    db.session.commit()

    return [serialize_notification(notification) for notification in notifications]