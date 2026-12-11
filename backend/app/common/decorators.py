from functools import wraps

from flask_jwt_extended import get_jwt, verify_jwt_in_request

from app.auth.services import get_current_user
from app.common.errors import ForbiddenError


def role_required(*allowed_roles):
    def wrapper(fn):
        @wraps(fn)
        def decorated(*args, **kwargs):
            verify_jwt_in_request()

            claims = get_jwt()
            user_role = claims.get("role")

            if user_role not in allowed_roles:
                raise ForbiddenError(message="You do not have permission to access this resource")

            # Verify user is active by calling get_current_user()
            # This also validates token_version
            get_current_user()

            return fn(*args, **kwargs)

        return decorated

    return wrapper