from typing import Any

from flask import Response, jsonify, request

from core import app
from utils.responses import error_response

BASE_URL = "/api"


@app.route(f"{BASE_URL}/health")
def health():
    return jsonify({"status": "ok", "version": "1"})


@app.route(f"{BASE_URL}/card/submit", methods=["POST"])
def submit_card() -> tuple[Response, int]:
    payload: Any = request.get_json(silent=True)
    
    if not isinstance(payload, dict):
        return error_response(400, "invalid_json_body", "JSON body is invalid")
    if set(payload) != {"password", "username", "first_name", "last_name", "balance", "card_number"}:
        return error_response(400, "invalid_json_structure", "JSON doesn't have required keys")
