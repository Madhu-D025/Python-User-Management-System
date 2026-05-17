from sqlalchemy.orm import Session
from app.repositories.user_repository import UserRepository
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate
from app.services.auth_service import AuthService
from werkzeug.exceptions import NotFound, Conflict
from typing import List

class UserService:
    def __init__(self, db: Session):
        self.user_repo = UserRepository(db)

    def create_user(self, user_in: UserCreate) -> User:
        user = self.user_repo.get_user_by_email(user_in.email)
        if user:
            raise Conflict("User with this email already exists.")
        
        hashed_password = AuthService.get_password_hash(user_in.password)
        db_user = User(
            name=user_in.name,
            email=user_in.email,
            password=hashed_password
        )
        return self.user_repo.create_user(db_user)

    def get_user(self, user_id: int) -> User:
        user = self.user_repo.get_user_by_id(user_id)
        if not user:
            raise NotFound("User not found.")
        return user

    def get_users(self, skip: int = 0, limit: int = 100) -> List[User]:
        return self.user_repo.get_users(skip=skip, limit=limit)

    def update_user(self, user_id: int, user_in: UserUpdate) -> User:
        user = self.user_repo.get_user_by_id(user_id)
        if not user:
            raise NotFound("User not found.")
        
        update_data = user_in.model_dump(exclude_unset=True)
        if "password" in update_data:
            update_data["password"] = AuthService.get_password_hash(update_data["password"])
            
        for field, value in update_data.items():
            setattr(user, field, value)
            
        return self.user_repo.update_user(user)

    def delete_user(self, user_id: int):
        user = self.user_repo.get_user_by_id(user_id)
        if not user:
            raise NotFound("User not found.")
        self.user_repo.delete_user(user)
