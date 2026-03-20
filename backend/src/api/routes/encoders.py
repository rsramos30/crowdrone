from fastapi import APIRouter, Depends, status

from src.core.auth.dependencies import require_roles
from src.core.auth.models import Role
from src.core.exceptions import FeatureNotReadyError

router = APIRouter(prefix="/encoders", tags=["Encoders"])


@router.post("", status_code=status.HTTP_201_CREATED)
def create_encoder(_: None = Depends(require_roles(Role.admin))) -> None:
    raise FeatureNotReadyError("Encoder registration will be implemented in US2.")


@router.get("", status_code=status.HTTP_200_OK)
def list_encoders(
    _: None = Depends(require_roles(Role.admin, Role.researcher, Role.annotator)),
) -> list[dict]:
    return []

