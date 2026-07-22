from __future__ import annotations

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.app.api.router import api_router
from backend.app.db.neo4j import close_driver
from backend.app.db.postgres import engine
from backend.app.models.base import Base
from backend.app.utils.logger import logger


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application startup and shutdown lifecycle.
    """
    try:
        logger.info("Starting Project CONTEXT...")

        Base.metadata.create_all(bind=engine)

        yield

    finally:
        logger.info("Shutting down Project CONTEXT...")

        close_driver()
        engine.dispose()


app = FastAPI(
    title="Project CONTEXT API",
    description="Operational Context Engine for Industrial Safety Intelligence",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(
    api_router,
    prefix="/api/v1",
)


@app.get("/")
def root():
    return {
        "project": "Project CONTEXT",
        "version": "1.0.0",
        "status": "running",
        "docs": "/docs",
        "redoc": "/redoc",
    }


@app.get("/ping")
def ping():
    return {
        "message": "pong",
    }