from flask import Response, jsonify


def success_response(status_code: int, code: str, message: str, data: dict | None = None) -> tuple[Response, int]:
    """
    Build the standard success response structure.

    parameters:
        code: application-level code for the frontend to branch on. Distinct from status_code,
        status_code only carries HTTP-level success/failure.
        message: human-readable text for display/logging only. Never used for branching on either side.
    """
    return jsonify({"success": True, "code": code, "message": message, "data": data}), status_code


def error_response(status_code: int, code: str, message: str, data: dict | None = None) -> tuple[Response, int]:
    """
    Build the standard error response structure. See success_response for what code and message
    mean — identical contract here.
    """
    return jsonify({"success": False, "code": code, "message": message, "data": data}), status_code
