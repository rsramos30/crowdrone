from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from src.api.deps import get_db_session
from src.core.auth.dependencies import require_roles
from src.core.auth.models import Role
from src.domain.animals.repository import AnimalRepository
from src.domain.animals.schemas import AnimalCreate, AnimalRead

router = APIRouter(prefix="/animals", tags=["Animals"])


@router.post("", response_model=AnimalRead, status_code=status.HTTP_201_CREATED)
def create_animal(
    payload: AnimalCreate,
    session: Session = Depends(get_db_session),
    _: None = Depends(require_roles(Role.admin, Role.researcher)),
) -> AnimalRead:
    repository = AnimalRepository(session)
    return AnimalRead.model_validate(repository.create(payload))


@router.get("", response_model=list[AnimalRead], status_code=status.HTTP_200_OK)
def list_animals(
    session: Session = Depends(get_db_session),
    _: None = Depends(require_roles(Role.admin, Role.researcher, Role.annotator)),
) -> list[AnimalRead]:
    repository = AnimalRepository(session)
    return [AnimalRead.model_validate(item) for item in repository.list_all()]

