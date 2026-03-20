from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from src.core.exceptions import NotFoundError
from src.domain.missions.models import FlightMission
from src.domain.missions.schemas import FlightMissionCreate
from src.domain.sessions.models import SessionEntity
from src.services.missions.validation import evaluate_mission_metadata


class FlightMissionRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def create(self, payload: FlightMissionCreate) -> FlightMission:
        session_entity = self.session.get(SessionEntity, payload.session_id)
        if session_entity is None:
            raise NotFoundError(f"Session '{payload.session_id}' was not found.")

        validation = evaluate_mission_metadata(payload)
        mission = FlightMission(**payload.model_dump(), status=validation.mission_status)
        self.session.add(mission)
        self.session.commit()
        self.session.refresh(mission)
        return mission

    def get(self, mission_id: str) -> FlightMission | None:
        return self.session.get(FlightMission, mission_id)

    def list_all(self) -> list[FlightMission]:
        return list(self.session.scalars(select(FlightMission).order_by(FlightMission.created_at.desc())))

