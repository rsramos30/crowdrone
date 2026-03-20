from __future__ import annotations

from src.core.config import Settings
from src.core.storage.base import StorageAdapter
from src.core.storage.local import LocalStorageAdapter
from src.core.storage.s3 import S3StorageAdapter


def get_storage_adapter(settings: Settings) -> StorageAdapter:
    if settings.storage_backend == "s3":
        return S3StorageAdapter(
            bucket=settings.s3_bucket,
            endpoint_url=settings.s3_endpoint_url,
            access_key_id=settings.s3_access_key_id,
            secret_access_key=settings.s3_secret_access_key,
        )
    return LocalStorageAdapter(settings.resolved_local_storage_path)


def ensure_storage_ready(settings: Settings) -> None:
    get_storage_adapter(settings).ensure_ready()
