from datetime import datetime

from pydantic import BaseModel, ConfigDict


class SessionCreate(BaseModel):
    label: str
    date_start: datetime
    date_end: datetime | None = None
    location: str | None = None
    lighting_condition: str | None = None
    notes: str | None = None


class SessionRead(SessionCreate):
    model_config = ConfigDict(from_attributes=True)

    id: str

