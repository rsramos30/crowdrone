from __future__ import annotations

from pathlib import Path

import yaml

from src.core.config import get_settings


def test_contract_paths_are_exposed(client) -> None:
    contract_path = Path(__file__).resolve().parents[2] / ".." / "specs" / "001-uav-bovine-reid-app" / "contracts" / "api-openapi.yaml"
    contract = yaml.safe_load(contract_path.read_text(encoding="utf-8"))
    app_openapi = client.app.openapi()
    prefix = get_settings().api_prefix

    for path, methods in contract["paths"].items():
        resolved_path = f"{prefix}{path}"
        assert resolved_path in app_openapi["paths"]
        for method in methods:
            assert method in app_openapi["paths"][resolved_path]
