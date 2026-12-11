from app.auth.services import serialize_user
from app.common.errors import ConflictError, NotFoundError
from app.extensions import db
from app.users.models import User
from app.users.schemas import validate_user_update_payload


def get_users_by_role(role_name: str | None = None) -> list[dict]:
    query = User.query

    if role_name:
        query = query.join(User.role).filter_by(name=role_name)

    users = query.order_by(User.id.asc()).all()

    return [serialize_user(user) for user in users]


def get_user_by_id(user_id: int) -> dict:
    user = db.session.get(User, user_id)

    if not user:
        raise NotFoundError(message="User not found")

    return serialize_user(user)


def update_user(user_id: int, data: dict) -> dict:
    validate_user_update_payload(data)

    user = db.session.get(User, user_id)

    if not user:
        raise NotFoundError(message="User not found")

    if "email" in data:
        email = data["email"].lower().strip()
        existing = User.query.filter(User.email == email, User.id != user.id).first()

        if existing:
            raise ConflictError(message="Email is already used by another user")

        user.email = email

    if "name" in data:
        user.name = data["name"].strip()

    if "phone" in data:
        user.phone = data["phone"]

    if "gender" in data:
        user.gender = data["gender"]

    if "is_active" in data:
        user.is_active = bool(data["is_active"])

    db.session.commit()

    return serialize_user(user)


def delete_user(user_id: int) -> None:
    user = db.session.get(User, user_id)

    if not user:
        raise NotFoundError(message="User not found")

    db.session.delete(user)
    db.session.commit()