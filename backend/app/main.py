from fastapi import FastAPI

from backend.app.api.router import api_router
from backend.app.core.config import settings


app = FastAPI(
    title=settings.APP_NAME,
    description="Intelligent energy management for smart buildings and townships",
    version=settings.APP_VERSION,
    debug=settings.DEBUG
)


app.include_router(api_router, prefix="/api/v1")


@app.get("/")
def home():
    return {
        "message": "Welcome to the Energy Management Digital Twin",
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION
    }
