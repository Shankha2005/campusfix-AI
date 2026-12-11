from werkzeug.exceptions import HTTPException
from app.common.response import error_response

class AppError(Exception):
    status_code = 400
    message = "Application error"

    def __init__(self, message: str | None = None, status_code: int | None = None):
        self.message = message or self.message
        self.status_code = status_code or self.status_code
        super().__init__(self.message)

class ValidationError(AppError):
    status_code = 422
    message = "Validation failed"

class NotFoundError(AppError):
    status_code = 404
    message = "Resource not found"

class UnauthorizedError(AppError):
    status_code = 401
    message = "Unauthorized"

class ForbiddenError(AppError):
    status_code = 403
    message = "Forbidden"

class ConflictError(AppError):
    status_code = 409
    message = "Conflict"

def register_error_handlers(app):
    @app.errorhandler(AppError)
    def handle_app_error(error: AppError):
        return error_response(
            message=error.message,
            status_code=error.status_code,
        )

    @app.errorhandler(HTTPException)
    def handle_http_exception(error: HTTPException):
        return error_response(
            message=error.description,
            status_code=error.code or 500,
        )

    @app.errorhandler(Exception)
    def handle_unexpected_error(error: Exception):
        if app.config.get("TESTING"):
            raise error

        return error_response(
            message="Internal server error",
            status_code=500,
        )