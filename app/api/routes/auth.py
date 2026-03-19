from fastapi import APIRouter, Depends

from app.core.config import Settings, get_settings
from app.schemas.auth import LoginRequest, TokenResponse

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/demo-login", response_model=TokenResponse, summary="Return a demo token")
def demo_login(
    payload: LoginRequest,
    settings: Settings = Depends(get_settings),
) -> TokenResponse:
    return TokenResponse(
        access_token=settings.demo_token,
        user_id="user-demo",
        full_name=payload.full_name.strip(),
    )
