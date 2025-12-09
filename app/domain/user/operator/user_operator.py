from typing import Any, Dict, List

from sqlalchemy.orm import Session

from app.domain.user.repository import user_repository
from app.domain.user.schema.user_schema import UserCreate, UserResponse
from app.domain.user.model.user import User

def find_user_by_id(db: Session, user_id: int) -> UserResponse:
    return user_repository.find_by_id(db, user_id)

def find_user_by_email(db: Session, email: str) -> UserResponse:
    return user_repository.find_by_email(db, email)

def find_user_by_name(db: Session, name: str) -> UserResponse:
    return user_repository.find_by_name(db, name)

def find_users(db: Session, skip: int = 0, limit: int = 10) -> List[UserResponse]:
    return user_repository.find_all(db, skip, limit)

def create_user(db: Session, user: UserCreate) -> UserResponse:
    return user_repository.create(db, user)

def delete_user(db: Session, db_user: User) -> Dict[str, Any]:
    return user_repository.delete(db, db_user)