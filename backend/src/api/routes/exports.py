from fastapi import APIRouter, Depends, status

from src.core.auth.dependencies import require_roles
from src.core.auth.models import Role
from src.core.exceptions import FeatureNotReadyError

router = APIRouter(prefix="/exports", tags=["Exports"])


@router.post("", status_code=status.HTTP_202_ACCEPTED)
def create_export(_: None = Depends(require_roles(Role.admin, Role.researcher))) -> None:
    raise FeatureNotReadyError("Export bundles will be implemented in US5.")
