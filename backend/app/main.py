from fastapi import FastAPI

from backend.app.api.router import api_router
from backend.app.config.settings import settings

app = FastAPI(
    title=settings.application_name,
    version=settings.version,
)

app.include_router(api_router)


@app.get("/")
def root():
    return {
        "application": settings.application_name,
        "version": settings.version,
        "status": "running",
    }