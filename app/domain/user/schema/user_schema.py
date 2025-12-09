from pydantic import BaseModel, EmailStr
from app.domain.user.enum.user_status import UserStatus
from datetime import datetime

class UserCreate(BaseModel):
    provider: str
    provider_id: int
    email: EmailStr
    name: str

# class UserRequest():
#   pass

class UserResponse(BaseModel):
    user_id: int
    oauth_id: str
    provider: str
    email: EmailStr
    name: str
    
    created_at: datetime
    updated_at: datetime
    status: UserStatus

    class Config:
        from_attributes = True