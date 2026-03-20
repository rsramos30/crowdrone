from pydantic import BaseModel, ConfigDict


class AnimalCreate(BaseModel):
    field_tag: str
    name: str | None = None
    breed: str | None = None
    sex: str | None = None
    notes: str | None = None


class AnimalRead(AnimalCreate):
    model_config = ConfigDict(from_attributes=True)

    id: str
    status: str

