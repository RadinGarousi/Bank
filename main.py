from flask import jsonify

from core import app

BASE_URL = "/api"


@app.route(f"{BASE_URL}/health")
def health():
    return jsonify({"status": "ok", "version": "1"})


