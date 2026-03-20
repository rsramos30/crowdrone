from fastapi import APIRouter

from src.api.routes import (
    animals,
    assets,
    encoders,
    experiments,
    exports,
    gallery,
    identification,
    missions,
    processing,
    sessions,
)

api_router = APIRouter()
api_router.include_router(animals.router)
api_router.include_router(sessions.router)
api_router.include_router(missions.router)
api_router.include_router(assets.router)
api_router.include_router(processing.router)
api_router.include_router(encoders.router)
api_router.include_router(gallery.router)
api_router.include_router(identification.router)
api_router.include_router(experiments.router)
api_router.include_router(exports.router)
