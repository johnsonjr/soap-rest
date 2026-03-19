from dataclasses import dataclass

from fastapi import Depends, Header, HTTPException, Request, status

from app.core.config import Settings, get_settings
from app.services.task_service import TaskService


@dataclass(slots=True)
class CurrentUser:
    id: str
    email: str
    full_name: str


def get_settings_dep() -> Settings:
    return get_settings()


def get_task_service(request: Request) -> TaskService:
    return request.app.state.task_service


def get_current_user(
    authorization: str | None = Header(default=None),
    settings: Settings = Depends(get_settings_dep),
) -> CurrentUser:
    expected_header = f"Bearer {settings.demo_token}"

    if authorization != expected_header:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing or invalid demo token.",
        )

    return CurrentUser(
        id="user-demo",
        email="demo@example.com",
        full_name="Demo User",
    )
