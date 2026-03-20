from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class ProcessingJobPayload:
    video_asset_id: str
    pipeline_config: dict
    encoder_version_id: str | None = None
