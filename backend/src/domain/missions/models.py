from __future__ import annotations

from sqlalchemy import Float, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from src.db.base import Base, TimestampMixin, UUIDPrimaryKeyMixin
from src.domain.enums import MissionStatus


class FlightMission(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "flight_missions"

    session_id: Mapped[str] = mapped_column(ForeignKey("sessions.id"), index=True)
    platform_name: Mapped[str] = mapped_column(String(160))
    sensor_name: Mapped[str | None] = mapped_column(String(160), nullable=True)
    lens_info: Mapped[str | None] = mapped_column(String(160), nullable=True)
    gimbal_mode: Mapped[str | None] = mapped_column(String(100), nullable=True)
    altitude_agl_m: Mapped[float] = mapped_column(Float)
    velocity_mps: Mapped[float] = mapped_column(Float)
    fps: Mapped[float] = mapped_column(Float)
    resolution_width: Mapped[int] = mapped_column(Integer)
    resolution_height: Mapped[int] = mapped_column(Integer)
    shutter_info: Mapped[str | None] = mapped_column(String(120), nullable=True)
    compression_profile: Mapped[str | None] = mapped_column(String(120), nullable=True)
    status: Mapped[str] = mapped_column(String(32), default=MissionStatus.metadata_pending.value)

