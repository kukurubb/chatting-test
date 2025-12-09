import datetime

from sqlalchemy import Column, BigInteger, String, DateTime, Enum
from app.common.database import Base
from app.domain.user.enum.user_status import UserStatus

class User(Base):
    __tablename__ = 'users'

    user_id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)
    oauth_id = Column(String(100), unique=True, nullable=False)
    provider = Column(String(50), nullable=False)
    provider_id = Column(BigInteger, nullable=False)
    name = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    
    created_at = Column(DateTime, nullable=False, default=datetime.datetime.now)
    updated_at = Column(DateTime, nullable=False, default=datetime.datetime.now)
    status = Column(Enum(UserStatus), nullable=False, default=UserStatus.ACTIVE)