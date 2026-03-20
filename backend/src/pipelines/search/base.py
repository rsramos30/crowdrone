from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


@dataclass(slots=True)
class VectorIndexBuildResult:
    artifact_uri: str
    checksum: str
    backend_type: str


class VectorIndexBackend(Protocol):
    def build_snapshot(self, vectors: list[list[float]], labels: list[str]) -> VectorIndexBuildResult:
        ...

