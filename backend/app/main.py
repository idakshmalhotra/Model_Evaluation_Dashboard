from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes.experiments import router as experiments_router
from app.api.routes.health import router as health_router
from app.api.routes.prompts import router as prompts_router
from app.core.config import get_settings
from app.core.logging import LoggingMiddleware, configure_logging

settings = get_settings()
configure_logging()

app = FastAPI(title=settings.app_name, version=settings.app_version, debug=settings.debug)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.add_middleware(LoggingMiddleware)

app.include_router(health_router)
app.include_router(experiments_router, prefix=settings.api_v1_prefix)
app.include_router(prompts_router, prefix=settings.api_v1_prefix)
