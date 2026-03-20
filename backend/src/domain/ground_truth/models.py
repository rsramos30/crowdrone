from __future__ import annotations

from sqlalchemy import Float, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from src.db.base import Base, TimestampMixin, UUIDPrimaryKeyMixin
from src.domain.enums import GroundTruthSourceType


class GroundTruthObservation(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "ground_truth_observations"

    animal_id: Mapped[str] = mapped_column(ForeignKey("animals.id"), index=True)
    session_id: Mapped[str] = mapped_column(ForeignKey("sessions.id"), index=True)
    flight_mission_id: Mapped[str | None] = mapped_column(ForeignKey("flight_missions.id"), nullable=True)
    source_type: Mapped[str] = mapped_column(String(32), default=GroundTruthSourceType.manual.value)
    time_start_ms: Mapped[int] = mapped_column(Integer)
    time_end_ms: Mapped[int] = mapped_column(Integer)
    confidence: Mapped[float | None] = mapped_column(Float, nullable=True)
    validated_by: Mapped[str | None] = mapped_column(String(120), nullable=True)
    notes: Mapped[str | None] = mapped_column(String(500), nullable=True)

