from fastapi import APIRouter

from backend.app.api import (
    attention,
    context,
    dashboard,
    database,
    data_fusion,
    decision,
    health,
    incidents,
    permits,
    reasoning,
)

api_router = APIRouter()

# ---------------------------------------------------------
# Core
# ---------------------------------------------------------

api_router.include_router(
    health.router,
)

api_router.include_router(
    database.router,
)

# ---------------------------------------------------------
# Data Fusion
# ---------------------------------------------------------

api_router.include_router(
    data_fusion.router,
)

# ---------------------------------------------------------
# Operational APIs
# ---------------------------------------------------------

api_router.include_router(
    dashboard.router,
)

api_router.include_router(
    context.router,
)

api_router.include_router(
    attention.router,
)

api_router.include_router(
    reasoning.router,
)

api_router.include_router(
    decision.router,
)

# ---------------------------------------------------------
# Domain APIs
# ---------------------------------------------------------

api_router.include_router(
    incidents.router,
)

api_router.include_router(
    permits.router,
)