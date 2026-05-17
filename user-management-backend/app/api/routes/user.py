from flask import Blueprint, request, jsonify
from pydantic import ValidationError
from app.db.session import SessionLocal
from app.schemas.user import UserCreate, UserUpdate, UserResponse
from app.services.user_service import UserService
from app.auth.decorators import token_required

user_bp = Blueprint('users', __name__, url_prefix='/api/users')

@user_bp.route('', methods=['POST'])
def create_user():
    try:
        data = request.get_json()
        user_in = UserCreate(**data)
    except ValidationError as e:
        return jsonify({"message": "Validation Error", "errors": e.errors()}), 400

    db = SessionLocal()
    try:
        user_service = UserService(db)
        user = user_service.create_user(user_in)
        return jsonify(UserResponse.model_validate(user).model_dump(mode='json')), 201
    finally:
        db.close()

@user_bp.route('', methods=['GET'])
@token_required
def get_users(current_user_id):
    skip = request.args.get("skip", default=0, type=int)
    limit = request.args.get("limit", default=100, type=int)

    db = SessionLocal()
    try:
        user_service = UserService(db)
        users = user_service.get_users(skip=skip, limit=limit)
        return jsonify([UserResponse.model_validate(u).model_dump(mode='json') for u in users]), 200
    finally:
        db.close()

@user_bp.route('/<int:user_id>', methods=['GET'])
@token_required
def get_user(current_user_id, user_id):
    db = SessionLocal()
    try:
        user_service = UserService(db)
        user = user_service.get_user(user_id)
        return jsonify(UserResponse.model_validate(user).model_dump(mode='json')), 200
    finally:
        db.close()

@user_bp.route('/<int:user_id>', methods=['PUT'])
@token_required
def update_user(current_user_id, user_id):
    try:
        data = request.get_json()
        user_in = UserUpdate(**data)
    except ValidationError as e:
        return jsonify({"message": "Validation Error", "errors": e.errors()}), 400

    db = SessionLocal()
    try:
        user_service = UserService(db)
        user = user_service.update_user(user_id, user_in)
        return jsonify(UserResponse.model_validate(user).model_dump(mode='json')), 200
    finally:
        db.close()

@user_bp.route('/<int:user_id>', methods=['DELETE'])
@token_required
def delete_user(current_user_id, user_id):
    db = SessionLocal()
    try:
        user_service = UserService(db)
        user_service.delete_user(user_id)
        return '', 204
    finally:
        db.close()
