from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "FastAPI MVP Sample"
    app_version: str = "0.1.0"
    env: str = "local"
    api_v1_prefix: str = "/api/v1"
    debug: bool = True
    seed_demo_data: bool = True
    demo_token: str = "demo-token"
    allow_signup: bool = True

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
