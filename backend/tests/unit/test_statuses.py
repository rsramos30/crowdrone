from __future__ import annotations

from src.domain.enums import MissionStatus
from src.domain.missions.schemas import FlightMissionCreate
from src.services.missions.validation import evaluate_mission_metadata


def test_mission_without_sensor_metadata_is_pending() -> None:
    payload = FlightMissionCreate(
        session_id="session-1",
        platform_name="Mavic 3",
        altitude_agl_m=25,
        velocity_mps=3,
        fps=30,
        resolution_width=1920,
        resolution_height=1080,
    )

    result = evaluate_mission_metadata(payload)

    assert result.is_complete is False
    assert "sensor_name" in result.missing_fields
    assert result.mission_status == MissionStatus.metadata_pending.value


def test_mission_with_required_scientific_metadata_is_ready() -> None:
    payload = FlightMissionCreate(
        session_id="session-1",
        platform_name="Mavic 3",
        sensor_name="Hasselblad",
        gimbal_mode="follow",
        altitude_agl_m=25,
        velocity_mps=3,
        fps=30,
        resolution_width=1920,
        resolution_height=1080,
    )

    result = evaluate_mission_metadata(payload)

    assert result.is_complete is True
    assert result.missing_fields == []
    assert result.mission_status == MissionStatus.ready.value

