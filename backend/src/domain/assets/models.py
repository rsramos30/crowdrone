from __future__ import annotations

from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from src.db.base import Base, TimestampMixin, UUIDPrimaryKeyMixin
from src.domain.enums import IngestionStatus, MetadataStatus


class VideoAsset(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "video_assets"

    flight_mission_id: Mapped[str] = mapped_column(ForeignKey("flight_missions.id"), index=True)
    original_filename: Mapped[str] = mapped_column(String(255))
    storage_uri: Mapped[str] = mapped_column(String(512))
    checksum: Mapped[str] = mapped_column(String(128), index=True)
    duration_ms: Mapped[int | None] = mapped_column(Integer, nullable=True)
    size_bytes: Mapped[int] = mapped_column(Integer)
    ingestion_status: Mapped[str] = mapped_column(String(32), default=IngestionStatus.uploaded.value)
    metadata_status: Mapped[str] = mapped_column(String(32), default=MetadataStatus.pending_review.value)
    captured_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

