from fastapi import APIRouter, Depends, status

from src.core.auth.dependencies import require_roles
from src.core.auth.models import Role
from src.core.exceptions import FeatureNotReadyError

router = APIRouter(prefix="/processing-runs", tags=["Processing"])


@router.post("", status_code=status.HTTP_202_ACCEPTED)
def create_processing_run(_: None = Depends(require_roles(Role.admin, Role.researcher))) -> None:
    raise FeatureNotReadyError("Processing pipeline will be implemented in US2.")


@router.get("", status_code=status.HTTP_200_OK)
def list_processing_runs(
    _: None = Depends(require_roles(Role.admin, Role.researcher, Role.annotator)),
) -> list[dict]:
    return []


@router.get("/{run_id}", status_code=status.HTTP_200_OK)
def get_processing_run(
    run_id: str,
    _: None = Depends(require_roles(Role.admin, Role.researcher, Role.annotator)),
) -> dict:
    raise FeatureNotReadyError(f"Processing run detail '{run_id}' will be implemented in US2.")

