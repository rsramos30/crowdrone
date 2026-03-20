from __future__ import annotations

from pathlib import Path
from uuid import uuid4

from fastapi import UploadFile
from sqlalchemy import select
from sqlalchemy.orm import Session

from src.core.exceptions import NotFoundError
from src.core.logging.audit import audit_event
from src.core.storage.base import StorageAdapter
from src.domain.assets.models import VideoAsset
from src.domain.enums import IngestionStatus, MetadataStatus, MissionStatus
from src.domain.missions.models import FlightMission


class VideoAssetRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def create_from_upload(self, flight_mission_id: str, upload: UploadFile, storage: StorageAdapter) -> VideoAsset:
        mission = self.session.get(FlightMission, flight_mission_id)
        if mission is None:
            raise NotFoundError(f"Flight mission '{flight_mission_id}' was not found.")

        safe_name = Path(upload.filename or "upload.bin").name
        destination_key = f"missions/{flight_mission_id}/{uuid4()}-{safe_name}"
        stored = storage.save_upload(destination_key=destination_key, upload=upload)
        asset = VideoAsset(
            flight_mission_id=flight_mission_id,
            original_filename=safe_name,
            storage_uri=stored.uri,
            checksum=stored.checksum,
            size_bytes=stored.size_bytes,
            ingestion_status=IngestionStatus.uploaded.value,
            metadata_status=(
                MetadataStatus.complete.value
                if mission.status == MissionStatus.ready.value
                else MetadataStatus.pending_review.value
            ),
        )
        self.session.add(asset)
        self.session.commit()
        self.session.refresh(asset)
        audit_event(
            "asset.uploaded",
            asset_id=asset.id,
            flight_mission_id=flight_mission_id,
            checksum=asset.checksum,
            metadata_status=asset.metadata_status,
        )
        return asset

    def list_all(self) -> list[VideoAsset]:
        return list(self.session.scalars(select(VideoAsset).order_by(VideoAsset.created_at.desc())))
