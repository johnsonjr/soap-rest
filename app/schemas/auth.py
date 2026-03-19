from pydantic import BaseModel, Field


class LoginRequest(BaseModel):
    email: str = Field(examples=["demo@example.com"])
    full_name: str = Field(default="Demo User", min_length=1, max_length=80)


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user_id: str
    full_name: str
