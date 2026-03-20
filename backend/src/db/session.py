from __future__ import annotations

from functools import lru_cache

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from src.core.config import get_settings
from src.db import models  # noqa: F401
from src.db.base import Base


@lru_cache
def get_engine(database_url: str):
    connect_args = {"check_same_thread": False} if database_url.startswith("sqlite") else {}
    return create_engine(database_url, future=True, connect_args=connect_args)


@lru_cache
def get_session_factory(database_url: str):
    return sessionmaker(
        bind=get_engine(database_url),
        autocommit=False,
        autoflush=False,
        class_=Session,
    )


def init_db() -> None:
    database_url = get_settings().database_url
    Base.metadata.create_all(bind=get_engine(database_url))
