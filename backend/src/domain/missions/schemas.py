from pydantic import BaseModel, ConfigDict


class FlightMissionCreate(BaseModel):
    session_id: str
    platform_name: str
    sensor_name: str | None = None
    lens_info: str | None = None
    gimbal_mode: str | None = None
    altitude_agl_m: float
    velocity_mps: float
    fps: float
    resolution_width: int
    resolution_height: int
    shutter_info: str | None = None
    compression_profile: str | None = None


class FlightMissionRead(FlightMissionCreate):
    model_config = ConfigDict(from_attributes=True)

    id: str
    status: str

