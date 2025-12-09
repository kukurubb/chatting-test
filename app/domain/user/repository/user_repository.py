from typing import Any, Dict, List
from sqlalchemy.orm import Session
from app.domain.user.model.user import User
from app.domain.user.schema.user_schema import UserCreate

def find_by_id(db: Session, user_id: int) -> User | None:
    return db.query(User).filter(User.user_id == user_id).first()

def find_by_email(db: Session, email: str) -> User | None:
    return db.query(User).filter(User.email == email).first()

def find_by_name(db: Session, name: str) -> User | None:
    return db.query(User).filter(User.name == name).first()

def find_all(db: Session, skip: int = 0, limit: int = 10) -> List[User]:
    return db.query(User).offset(skip).limit(limit).all()

def create(db: Session, user: UserCreate) -> User:
    oauth_id = user.provider + str(user.provider_id)

    db_user = User(
        oauth_id=oauth_id,
        provider=user.provider,
        provider_id=user.provider_id,
        name=user.name,
        email=user.email
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    return db_user

def delete(db: Session, db_user: User) -> Dict[str, Any]:
    db.delete(db_user)
    db.commit()
    return {"message": "User deleted successfully"}