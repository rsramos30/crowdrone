from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from src.api.deps import get_db_session
from src.core.auth.dependencies import require_roles
from src.core.auth.models import Role
from src.domain.missions.repository import FlightMissionRepository
from src.domain.missions.schemas import FlightMissionCreate, FlightMissionRead

router = APIRouter(prefix="/missions", tags=["Missions"])


@router.post("", response_model=FlightMissionRead, status_code=status.HTTP_201_CREATED)
def create_mission(
    payload: FlightMissionCreate,
    session: Session = Depends(get_db_session),
    _: None = Depends(require_roles(Role.admin, Role.researcher)),
) -> FlightMissionRead:
    repository = FlightMissionRepository(session)
    return FlightMissionRead.model_validate(repository.create(payload))


@router.get("", response_model=list[FlightMissionRead], status_code=status.HTTP_200_OK)
def list_missions(
    session: Session = Depends(get_db_session),
    _: None = Depends(require_roles(Role.admin, Role.researcher, Role.annotator)),
) -> list[FlightMissionRead]:
    repository = FlightMissionRepository(session)
    return [FlightMissionRead.model_validate(item) for item in repository.list_all()]

