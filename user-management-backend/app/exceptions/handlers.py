from flask import jsonify
from werkzeug.exceptions import HTTPException
from pydantic import ValidationError

def register_error_handlers(app):
    @app.errorhandler(HTTPException)
    def handle_http_exception(e):
        return jsonify({"message": e.description}), e.code

    @app.errorhandler(ValidationError)
    def handle_pydantic_validation_error(e):
        return jsonify({"message": "Validation Error", "errors": e.errors()}), 400

    @app.errorhandler(Exception)
    def handle_generic_exception(e):
        # In production we might not want to expose the raw exception text
        return jsonify({"message": f"An unexpected error occurred: {str(e)}"}), 500
