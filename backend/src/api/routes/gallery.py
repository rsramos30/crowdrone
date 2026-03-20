from fastapi import APIRouter, Depends, status

from src.core.auth.dependencies import require_roles
from src.core.auth.models import Role
from src.core.exceptions import FeatureNotReadyError

router = APIRouter(prefix="/gallery-snapshots", tags=["Gallery"])


@router.post("", status_code=status.HTTP_202_ACCEPTED)
def create_gallery_snapshot(_: None = Depends(require_roles(Role.admin, Role.researcher))) -> None:
    raise FeatureNotReadyError("Gallery snapshot creation will be implemented in US3.")


@router.post("/{gallery_id}/index", status_code=status.HTTP_202_ACCEPTED)
def build_index_snapshot(
    gallery_id: str,
    _: None = Depends(require_roles(Role.admin, Role.researcher)),
) -> None:
    raise FeatureNotReadyError(f"Index snapshot build for gallery '{gallery_id}' will be implemented in US3.")

