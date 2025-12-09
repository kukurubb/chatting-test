import httpx

from fastapi import APIRouter, Depends
from fastapi.responses import RedirectResponse
from fastapi import HTTPException, Request, Response
from sqlalchemy.orm import Session

from app.domain.auth.operator.kakao_oauth_operator import get_kakao_auth_url, handle_kakao_oauth_callback
from app.common.database import get_db

router = APIRouter(tags=["auth"])

@router.get("/api/auth/kakao")
async def kakao_login_request():
    """
    카카오 로그인 시작 URL을 생성하고 사용자에게 리다이렉트합니다.
    사용자는 이 URL을 통해 카카오 인증 페이지로 이동합니다.
    """
    auth_url = get_kakao_auth_url()
    print(auth_url)

    return RedirectResponse(auth_url)

@router.get("/login/oauth2/code/kakao")
async def kakao_auth_callback(request: Request, code: str = None, db: Session = Depends(get_db)):
    """
    카카오로부터 인가 코드(code)를 전달받아 Access Token 및 사용자 정보를 처리하는 엔드포인트입니다.
    이 URL은 KAKAO_REDIRECT_URI와 일치해야 합니다.
    """
    if request.query_params.get("error"):
        error_description = request.query_params.get("error_description", "Unknown error")
        print(f"카카오 인증 실패: {error_description}")
        return RedirectResponse(url="/login/fail", status_code=303)

    if not code:
        raise HTTPException(status_code=400, detail="Authorization code is missing.")
    
    try:
        # 인증 서비스 로직 호출: Access Token 발급 및 사용자 정보 처리
        user = handle_kakao_oauth_callback(db, code)
        
        # if user:
        #     # TODO: 
        #     # 1. 사용자 정보를 기반으로 서비스 세션 또는 JWT 토큰을 발급
        #     # 2. 클라이언트에게 토큰을 전달하거나 로그인 성공 페이지로 리다이렉트
            
        #     # 예시: 사용자 정보와 함께 성공 메시지 반환
        #     return {"message": "Kakao login successful!", "user_id": user.id, "user_name": user.name}
        # else:
        #     raise HTTPException(status_code=500, detail="Failed to process user information.")

    except httpx.HTTPStatusError as e:
        # 카카오 API 통신 중 발생한 HTTP 오류 처리 (400, 500 등)
        print(f"HTTP Error during token exchange or user info: {e}")
        raise HTTPException(status_code=400, detail="Kakao API communication error.")
        
    except Exception as e:
        print(f"Unexpected error: {e}")
        raise HTTPException(status_code=500, detail="Internal Server Error during OAuth process.")