from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "sns-backend"
    app_version: str = "0.1.0"
    environment: str = Field(default="development")

    database_url: str = Field(
        default="postgresql+asyncpg://postgres:postgres@localhost:5432/sns",
    )
    database_url_sync: str = Field(
        default="postgresql+psycopg2://postgres:postgres@localhost:5432/sns",
    )

    jwt_secret: str = Field(default="change-me-in-production-min-32-bytes-long")
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 15
    refresh_token_expire_days: int = 30

    github_oauth_client_id: str = ""
    github_oauth_client_secret: str = ""
    github_oauth_redirect_uri: str = "http://localhost:3000/api/auth/callback/github"

    resend_api_key: str = ""
    resend_from_email: str = "noreply@example.com"

    cors_origins: list[str] = Field(default_factory=lambda: ["http://localhost:3000"])


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
