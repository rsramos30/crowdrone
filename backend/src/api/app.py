from __future__ import annotations

from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.api.error_handlers import register_error_handlers
from src.api.router import api_router
from src.core.config import get_settings
from src.core.logging.setup import setup_logging
from src.core.storage.factory import ensure_storage_ready
from src.db.session import init_db


def create_app() -> FastAPI:
    settings = get_settings()

    @asynccontextmanager
    async def lifespan(_: FastAPI):
        setup_logging(settings.app_env)
        init_db()
        ensure_storage_ready(settings)
        yield

    app = FastAPI(
        title="UAV Bovine Re-ID Research App API",
        version="0.1.0",
        summary="API para cadastro cientifico, ingestao e pipeline UAV-only.",
        lifespan=lifespan,
    )
    app.include_router(api_router, prefix=settings.api_prefix)
    register_error_handlers(app)
    return app

