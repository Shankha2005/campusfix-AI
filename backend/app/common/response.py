from typing import Any, Optional
from flask import jsonify

def success_response(
    message: str = "Success",
    data: Optional[Any] = None,
    status_code: int = 200,
    meta: Optional[dict] = None,
):
    payload = {
        "success": True,
        "message": message,
        "data": data,
    }

    if meta is not None:
        payload["meta"] = meta

    return jsonify(payload), status_code

def error_response(
    message: str = "Something went wrong",
    status_code: int = 400,
    errors: Optional[Any] = None,
):
    payload = {
        "success": False,
        "message": message,
    }

    if errors is not None:
        payload["errors"] = errors

    return jsonify(payload), status_code