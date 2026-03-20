from fastapi import APIRouter, Depends, status

from src.core.auth.dependencies import require_roles
from src.core.auth.models import Role
from src.core.exceptions import FeatureNotReadyError

router = APIRouter(prefix="/experiments", tags=["Experiments"])


@router.post("", status_code=status.HTTP_202_ACCEPTED)
def create_experiment(_: None = Depends(require_roles(Role.admin, Role.researcher))) -> None:
    raise FeatureNotReadyError("Experiment orchestration will be implemented in US4.")


@router.get("", status_code=status.HTTP_200_OK)
def list_experiments(
    _: None = Depends(require_roles(Role.admin, Role.researcher, Role.annotator)),
) -> list[dict]:
    return []


@router.get("/{experiment_id}/report", status_code=status.HTTP_200_OK)
def get_experiment_report(
    experiment_id: str,
    _: None = Depends(require_roles(Role.admin, Role.researcher, Role.annotator)),
) -> dict:
    raise FeatureNotReadyError(f"Experiment report '{experiment_id}' will be implemented in US4.")

