from flask import Flask, Response
from werkzeug.exceptions import HTTPException

from utils.responses import error_response


app = Flask(__name__)
app.config.from_object('core.config.DevelopmentConfig')

@app.errorhandler(HTTPException)
def error_handler(error: HTTPException) -> tuple[Response, int]:
    return error_response(error.code, f"HTTP_{error.code}", error.description)