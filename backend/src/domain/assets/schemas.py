from pydantic import BaseModel, ConfigDict


class VideoAssetRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    flight_mission_id: str
    ingestion_status: str
    metadata_status: str
    checksum: str
    duration_ms: int | None = None

