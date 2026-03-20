from fastapi import APIRouter, Depends, status

from src.core.auth.dependencies import require_roles
from src.core.auth.models import Role
from src.core.exceptions import FeatureNotReadyError

router = APIRouter(prefix="/identification/queries", tags=["Identification"])


@router.post("", status_code=status.HTTP_202_ACCEPTED)
def create_identity_query(_: None = Depends(require_roles(Role.admin, Role.researcher))) -> None:
    raise FeatureNotReadyError("Identification query execution will be implemented in US3.")


@router.get("/{query_id}", status_code=status.HTTP_200_OK)
def get_identity_query(
    query_id: str,
    _: None = Depends(require_roles(Role.admin, Role.researcher, Role.annotator)),
) -> dict:
    raise FeatureNotReadyError(f"Identity query '{query_id}' will be implemented in US3.")

