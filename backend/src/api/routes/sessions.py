from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from src.api.deps import get_db_session
from src.core.auth.dependencies import require_roles
from src.core.auth.models import Role
from src.domain.sessions.repository import SessionRepository
from src.domain.sessions.schemas import SessionCreate, SessionRead

router = APIRouter(prefix="/sessions", tags=["Sessions"])


@router.post("", response_model=SessionRead, status_code=status.HTTP_201_CREATED)
def create_session(
    payload: SessionCreate,
    session: Session = Depends(get_db_session),
    _: None = Depends(require_roles(Role.admin, Role.researcher)),
) -> SessionRead:
    repository = SessionRepository(session)
    return SessionRead.model_validate(repository.create(payload))


@router.get("", response_model=list[SessionRead], status_code=status.HTTP_200_OK)
def list_sessions(
    session: Session = Depends(get_db_session),
    _: None = Depends(require_roles(Role.admin, Role.researcher, Role.annotator)),
) -> list[SessionRead]:
    repository = SessionRepository(session)
    return [SessionRead.model_validate(item) for item in repository.list_all()]

