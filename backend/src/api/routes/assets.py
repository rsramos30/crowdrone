from fastapi import APIRouter, Depends, File, Form, UploadFile, status
from sqlalchemy.orm import Session

from src.api.deps import get_db_session, get_storage
from src.core.auth.dependencies import require_roles
from src.core.auth.models import Role
from src.core.storage.base import StorageAdapter
from src.domain.assets.repository import VideoAssetRepository
from src.domain.assets.schemas import VideoAssetRead

router = APIRouter(prefix="/assets", tags=["Assets"])


@router.post("/upload", response_model=VideoAssetRead, status_code=status.HTTP_202_ACCEPTED)
def upload_asset(
    flight_mission_id: str = Form(...),
    file: UploadFile = File(...),
    session: Session = Depends(get_db_session),
    storage: StorageAdapter = Depends(get_storage),
    _: None = Depends(require_roles(Role.admin, Role.researcher)),
) -> VideoAssetRead:
    repository = VideoAssetRepository(session)
    return VideoAssetRead.model_validate(
        repository.create_from_upload(flight_mission_id=flight_mission_id, upload=file, storage=storage)
    )


@router.get("", response_model=list[VideoAssetRead], status_code=status.HTTP_200_OK)
def list_assets(
    session: Session = Depends(get_db_session),
    _: None = Depends(require_roles(Role.admin, Role.researcher, Role.annotator)),
) -> list[VideoAssetRead]:
    repository = VideoAssetRepository(session)
    return [VideoAssetRead.model_validate(item) for item in repository.list_all()]

