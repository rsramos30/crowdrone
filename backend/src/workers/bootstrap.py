from __future__ import annotations

import logging
from dataclasses import dataclass
from typing import Any
from uuid import uuid4

from src.core.config import Settings

logger = logging.getLogger("uav_bovine_reid.queue")


@dataclass(slots=True)
class EnqueuedJob:
    job_id: str
    queue_name: str
    payload: dict[str, Any]


class InlineQueue:
    def enqueue(self, queue_name: str, payload: dict[str, Any]) -> EnqueuedJob:
        job = EnqueuedJob(job_id=str(uuid4()), queue_name=queue_name, payload=payload)
        logger.info("Queued inline job %s on %s", job.job_id, queue_name)
        return job


def bootstrap_queue(_: Settings) -> InlineQueue:
    return InlineQueue()

