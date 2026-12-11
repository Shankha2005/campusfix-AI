from flask_jwt_extended import create_access_token, create_refresh_token
from werkzeug.security import check_password_hash, generate_password_hash


def hash_password(password: str) -> str:
    return generate_password_hash(password)


def verify_password(password_hash: str, password: str) -> bool:
    return check_password_hash(password_hash, password)


def create_tokens_for_user(user):

    role_name = user.role.name if user.role else None

    additional_claims = {
        "role": role_name,
        "email": user.email,
        "name": user.name,
        "token_version": user.token_version,
    }

    access_token = create_access_token(
        identity=str(user.id),
        additional_claims=additional_claims,
    )

    refresh_token = create_refresh_token(
        identity=str(user.id),
        additional_claims=additional_claims,
    )

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
    }