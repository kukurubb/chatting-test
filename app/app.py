from fastapi import FastAPI

from app.common.database import create_tables

from app.domain.auth.router.kakao_oauth_router import router as kakao_oauth_router
from app.domain.user.router.user_router import router as user_router

create_tables()

app = FastAPI(
    title="oauth2 연습",
)

app.include_router(kakao_oauth_router)
app.include_router(user_router)