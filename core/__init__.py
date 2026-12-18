from flask import Flask, jsonify
from werkzeug.exceptions import HTTPException


app = Flask(__name__)
app.config.from_object('core.config.DevelopmentConfig')

@app.errorhandler(HTTPException)
def error_handler(error: HTTPException):
    """
    Handle HTTP exceptions and return a standardized JSON error response
    """
    return jsonify({"error": {"code": error.code, "name": error.name, "description": error.description}}), error.code
