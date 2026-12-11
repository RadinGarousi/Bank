from flask import jsonify, request

from core import app

BASE_URL = "/api"


@app.route(f"{BASE_URL}/health")
def health():
    return jsonify({"status": "ok", "version": "1"})

@app.route(f"{BASE_URL}/card/submit", methods=["POST"])
def submit_card():
    payload = request.get_json()