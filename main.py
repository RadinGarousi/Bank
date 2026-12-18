from typing import Any

from flask import Response, jsonify, request

from core import app
from utils.responses import error_response, success_response


BASE_URL = "/api"
card_storage: dict = {}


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

    card_storage[payload["username"]] = payload.copy()
    return success_response(200, "card_submitted", "Card submitted successfully")


@app.route(f"{BASE_URL}/card/verify", methods=["POST"])
def verify_card() -> tuple[Response, int]:
    pass
