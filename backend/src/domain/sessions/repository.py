from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from src.domain.sessions.models import SessionEntity
from src.domain.sessions.schemas import SessionCreate


class SessionRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def create(self, payload: SessionCreate) -> SessionEntity:
        session_entity = SessionEntity(**payload.model_dump())
        self.session.add(session_entity)
        self.session.commit()
        self.session.refresh(session_entity)
        return session_entity

    def get(self, session_id: str) -> SessionEntity | None:
        return self.session.get(SessionEntity, session_id)

    def list_all(self) -> list[SessionEntity]:
        return list(self.session.scalars(select(SessionEntity).order_by(SessionEntity.date_start.desc())))

