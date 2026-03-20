from __future__ import annotations

import json
import logging
from datetime import UTC, datetime
from typing import Any

logger = logging.getLogger("uav_bovine_reid.audit")


def audit_event(event: str, **payload: Any) -> None:
    logger.info(
        json.dumps(
            {
                "event": event,
                "timestamp": datetime.now(tz=UTC).isoformat(),
                "payload": payload,
            },
            default=str,
        )
    )

