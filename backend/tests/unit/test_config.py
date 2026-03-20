from __future__ import annotations

from pathlib import Path

from src.core.config import get_settings


def test_resolved_storage_path_uses_backend_directory(monkeypatch) -> None:
    monkeypatch.setenv("LOCAL_STORAGE_PATH", "./artifacts/storage")
    get_settings.cache_clear()

    settings = get_settings()

    assert settings.resolved_local_storage_path == (settings.backend_dir / Path("artifacts/storage")).resolve()

    get_settings.cache_clear()

