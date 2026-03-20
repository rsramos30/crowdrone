from __future__ import annotations

from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

from src.api.error_handlers import register_error_handlers
from src.core.auth.dependencies import require_roles
from src.core.auth.models import Role


def test_rejects_role_without_permission() -> None:
    app = FastAPI()
    register_error_handlers(app)

    @app.get("/admin")
    def admin_only(_: None = Depends(require_roles(Role.admin))) -> dict[str, bool]:
        return {"ok": True}

    client = TestClient(app)
    response = client.get("/admin", headers={"X-Role": "annotator"})

    assert response.status_code == 403


def test_accepts_authorized_role() -> None:
    app = FastAPI()
    register_error_handlers(app)

    @app.get("/research")
    def research_only(_: None = Depends(require_roles(Role.admin, Role.researcher))) -> dict[str, bool]:
        return {"ok": True}

    client = TestClient(app)
    response = client.get("/research", headers={"X-Role": "researcher"})

    assert response.status_code == 200
    assert response.json() == {"ok": True}
