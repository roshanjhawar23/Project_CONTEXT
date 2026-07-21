from fastapi import APIRouter

from backend.app.api.health import router as health_router
from backend.app.api.database import router as database_router
from backend.app.api.dashboard import router as dashboard_router
from backend.app.api.context import router as context_router
from backend.app.api.reasoning import router as reasoning_router
from backend.app.api.decision import router as decision_router
from backend.app.api.attention import router as attention_router

api_router = APIRouter()

api_router.include_router(health_router)
api_router.include_router(database_router)
api_router.include_router(dashboard_router)
api_router.include_router(context_router)
api_router.include_router(reasoning_router)
api_router.include_router(decision_router)
api_router.include_router(attention_router)