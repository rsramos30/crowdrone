from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from src.core.exceptions import ConflictError
from src.domain.animals.models import Animal
from src.domain.animals.schemas import AnimalCreate


class AnimalRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def create(self, payload: AnimalCreate) -> Animal:
        existing = self.session.scalar(select(Animal).where(Animal.field_tag == payload.field_tag))
        if existing:
            raise ConflictError(f"Animal with field_tag '{payload.field_tag}' already exists.")
        animal = Animal(**payload.model_dump())
        self.session.add(animal)
        self.session.commit()
        self.session.refresh(animal)
        return animal

    def list_all(self) -> list[Animal]:
        return list(self.session.scalars(select(Animal).order_by(Animal.created_at.desc())))

