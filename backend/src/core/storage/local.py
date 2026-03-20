from __future__ import annotations

import hashlib
import shutil
from pathlib import Path

from fastapi import UploadFile

from src.core.storage.base import StorageAdapter, StoredObject


class LocalStorageAdapter(StorageAdapter):
    def __init__(self, base_path: Path) -> None:
        self.base_path = base_path

    def ensure_ready(self) -> None:
        self.base_path.mkdir(parents=True, exist_ok=True)

    def save_upload(self, destination_key: str, upload: UploadFile) -> StoredObject:
        self.ensure_ready()
        destination = self.base_path / destination_key
        destination.parent.mkdir(parents=True, exist_ok=True)
        upload.file.seek(0)
        with destination.open("wb") as target:
            shutil.copyfileobj(upload.file, target)

        checksum = hashlib.sha256(destination.read_bytes()).hexdigest()
        size_bytes = destination.stat().st_size
        return StoredObject(uri=str(destination), checksum=checksum, size_bytes=size_bytes)

