from __future__ import annotations

import logging

from src.core.config import get_settings
from src.workers.bootstrap import bootstrap_queue


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s %(message)s")
    settings = get_settings()
    bootstrap_queue(settings)
    logging.getLogger("uav_bovine_reid.worker").info(
        "Worker bootstrap ready with backend '%s'.",
        settings.queue_backend,
    )


if __name__ == "__main__":
    main()

