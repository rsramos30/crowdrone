from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from fastapi import UploadFile


@dataclass(slots=True)
class StoredObject:
    uri: str
    checksum: str
    size_bytes: int


class StorageAdapter(Protocol):
    def save_upload(self, destination_key: str, upload: UploadFile) -> StoredObject:
        ...

    def ensure_ready(self) -> None:
        ...

