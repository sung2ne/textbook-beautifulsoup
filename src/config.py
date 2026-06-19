from pathlib import Path
from typing import Optional
from pydantic import HttpUrl
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    database_url: str = "sqlite:///data/prices.db"
    discord_webhook: Optional[HttpUrl] = None
    slack_webhook: Optional[HttpUrl] = None
    api_key: str  # 필수, 없으면 ValidationError

    smtp_host: Optional[str] = None
    smtp_user: Optional[str] = None
    smtp_password: Optional[str] = None


settings = Settings()
