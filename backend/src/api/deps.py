from collections.abc import Generator

from sqlalchemy.orm import Session

from src.core.config import Settings, get_settings
from src.core.storage.base import StorageAdapter
from src.core.storage.factory import get_storage_adapter
from src.db.session import get_session_factory


def get_db_session() -> Generator[Session, None, None]:
    session_factory = get_session_factory(get_settings().database_url)
    session = session_factory()
    try:
        yield session
    finally:
        session.close()


def get_app_settings() -> Settings:
    return get_settings()


def get_storage() -> StorageAdapter:
    return get_storage_adapter(get_settings())
