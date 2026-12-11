from flask import jsonify, request, abort

from core import app

BASE_URL = "/api"


@app.route(f"{BASE_URL}/health")
def health():
    return jsonify({"status": "ok", "version": "1"})

@app.route(f"{BASE_URL}/card/submit", methods=["POST"])
def submit_card():
    payload = request.get_json()
    if not isinstance(payload, dict) or set(payload) != {"password", "username", "first_name", "last_name", "balance", "card_number"}:
        return jsonify({"error": "Invalid JSON Structure"}), 400
