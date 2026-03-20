from __future__ import annotations

from dataclasses import dataclass

from src.domain.enums import MissionStatus
from src.domain.missions.schemas import FlightMissionCreate

REQUIRED_SCIENTIFIC_FIELDS = (
    "platform_name",
    "sensor_name",
    "gimbal_mode",
    "altitude_agl_m",
    "velocity_mps",
    "fps",
    "resolution_width",
    "resolution_height",
)


@dataclass(slots=True)
class MissionMetadataValidation:
    is_complete: bool
    missing_fields: list[str]
    mission_status: str


def evaluate_mission_metadata(payload: FlightMissionCreate) -> MissionMetadataValidation:
    values = payload.model_dump()
    missing_fields = [
        field_name
        for field_name in REQUIRED_SCIENTIFIC_FIELDS
        if values.get(field_name) in (None, "", 0)
    ]
    is_complete = not missing_fields
    return MissionMetadataValidation(
        is_complete=is_complete,
        missing_fields=missing_fields,
        mission_status=MissionStatus.ready.value if is_complete else MissionStatus.metadata_pending.value,
    )
