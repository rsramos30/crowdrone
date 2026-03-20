from __future__ import annotations

import hashlib
import json
from pathlib import Path

from src.pipelines.search.base import VectorIndexBackend, VectorIndexBuildResult


class FaissVectorIndexBackend(VectorIndexBackend):
    def __init__(self, output_dir: Path) -> None:
        self.output_dir = output_dir

    def build_snapshot(self, vectors: list[list[float]], labels: list[str]) -> VectorIndexBuildResult:
        self.output_dir.mkdir(parents=True, exist_ok=True)
        payload = {"vectors": vectors, "labels": labels, "backend": "faiss"}
        content = json.dumps(payload, sort_keys=True).encode("utf-8")
        checksum = hashlib.sha256(content).hexdigest()
        artifact = self.output_dir / f"{checksum}.json"
        artifact.write_bytes(content)
        return VectorIndexBuildResult(
            artifact_uri=str(artifact),
            checksum=checksum,
            backend_type="faiss",
        )

