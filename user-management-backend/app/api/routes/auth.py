from flask import Blueprint, request, jsonify
from pydantic import ValidationError
from werkzeug.exceptions import Unauthorized
from app.db.session import SessionLocal
from app.schemas.user import UserLogin
from app.repositories.user_repository import UserRepository
from app.services.auth_service import AuthService

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')

@auth_bp.route('/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        login_data = UserLogin(**data)
    except ValidationError as e:
        return jsonify({"message": "Validation Error", "errors": e.errors()}), 400

    db = SessionLocal()
    try:
        user_repo = UserRepository(db)
        user = user_repo.get_user_by_email(login_data.email)
        
        if not user or not AuthService.verify_password(login_data.password, user.password):
            raise Unauthorized("Invalid credentials")

        access_token = AuthService.create_access_token(data={"sub": user.id})
        
        return jsonify({
            "access_token": access_token,
            "token_type": "bearer"
        }), 200
    finally:
        db.close()
