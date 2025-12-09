from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.domain.user.schema.user_schema import UserCreate, UserResponse
from app.domain.user.operator import user_operator
from app.common.database import get_db

router = APIRouter(tags=["user"])

@router.post("/api/user", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    # 이메일 중복 체크
    if user_operator.find_user_by_email(db=db, email=user.email):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    user = user_operator.create_user(db=db, user=user)
    return user

@router.get("/api/user/email/{email}", response_model=UserResponse)
def find_user_by_email(email: str, db: Session = Depends(get_db)):
    user = user_operator.find_user_by_email(db=db, email=email)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return user

@router.get("/api/user/name/{name}", response_model=UserResponse)
def find_user_by_name(name: str, db: Session = Depends(get_db)):
    user = user_operator.find_user_by_name(db=db, name=name)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return user

@router.get("/api/user", response_model=List[UserResponse])
def find_users(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    users = user_operator.find_users(db=db, skip=skip, limit=limit)
    return users

# @router.patch("/{user_id}", response_model=UserInDB)
# def update_existing_user(user_id: int, user_in: UserUpdate, db: Session = Depends(get_db)):
#     """특정 ID의 사용자 정보를 부분적으로 업데이트합니다."""
#     db_user = user_crud.get_user_by_id(db, user_id=user_id)
#     if db_user is None:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail="User not found"
#         )
    
#     # 이메일 변경 시 중복 체크
#     if user_in.email and user_in.email != db_user.email:
#         if user_crud.get_user_by_email(db, email=user_in.email):
#              raise HTTPException(
#                 status_code=status.HTTP_400_BAD_REQUEST,
#                 detail="New email already registered by another user"
#             )

#     updated_user = user_crud.update_user(db, db_user=db_user, user_in=user_in)
#     return updated_user

@router.delete("/{user_id}", status_code=status.HTTP_200_OK)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    db_user = user_operator.find_user_by_id(db=db, user_id=user_id)
    if db_user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    return user_operator.delete_user(db, db_user=db_user)