from functools import wraps
from flask import request, jsonify
from app.auth.jwt_handler import decode_access_token

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        if "Authorization" in request.headers:
            auth_header = request.headers["Authorization"]
            if auth_header.startswith("Bearer "):
                token = auth_header.split(" ")[1]
        
        if not token:
            return jsonify({"message": "Token is missing!"}), 401

        decoded = decode_access_token(token)
        if not decoded:
            return jsonify({"message": "Token is invalid or expired!"}), 401

        current_user_id = decoded.get("sub")
        return f(current_user_id, *args, **kwargs)
    return decorated
