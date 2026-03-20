from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_env: str = Field(default="development", alias="APP_ENV")
    api_prefix: str = Field(default="/api/v1", alias="API_PREFIX")
    database_url: str = Field(default="sqlite:///./app.db", alias="DATABASE_URL")
    storage_backend: str = Field(default="local", alias="STORAGE_BACKEND")
    local_storage_path: Path = Field(default=Path("./data/storage"), alias="LOCAL_STORAGE_PATH")
    s3_bucket: str = Field(default="uav-bovine-reid", alias="S3_BUCKET")
    s3_endpoint_url: str | None = Field(default=None, alias="S3_ENDPOINT_URL")
    s3_access_key_id: str | None = Field(default=None, alias="S3_ACCESS_KEY_ID")
    s3_secret_access_key: str | None = Field(default=None, alias="S3_SECRET_ACCESS_KEY")
    queue_backend: str = Field(default="inline", alias="QUEUE_BACKEND")
    auth_header_name: str = Field(default="X-Role", alias="AUTH_HEADER_NAME")
    default_role: str = Field(default="researcher", alias="DEFAULT_ROLE")

    @property
    def backend_dir(self) -> Path:
        return Path(__file__).resolve().parents[2]

    @property
    def resolved_local_storage_path(self) -> Path:
        storage_path = self.local_storage_path
        if storage_path.is_absolute():
            return storage_path
        return (self.backend_dir / storage_path).resolve()


@lru_cache
def get_settings() -> Settings:
    return Settings()

