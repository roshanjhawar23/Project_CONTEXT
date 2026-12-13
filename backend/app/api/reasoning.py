from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.api.deps import get_db
from backend.app.services.context_service import ContextService
from backend.app.utils.serialize import to_jsonable

router = APIRouter(
    prefix="/reasoning",
    tags=["Reasoning Engine"],
)


def get_service(db: Session) -> ContextService:
    return ContextService()


@router.get("/health")
def health():
    """
    Reasoning Engine health check.
    """
    return {
        "status": "healthy",
        "service": "Reasoning Engine",
    }


@router.get("/dashboard")
def dashboard_reasoning(
    db: Session = Depends(get_db),
):
    """
    Returns dashboard context used by the reasoning engine.
    """
    service = get_service(db)
    return service.build_dashboard_context(db)


@router.get("/machine/{machine_id}")
def machine_reasoning(
    machine_id: int,
    db: Session = Depends(get_db),
):
    """
    Returns reasoning context for a machine.
    """
    service = get_service(db)

    result = service.build_machine_context(
        db=db,
        machine_id=machine_id,
    )

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Machine not found.",
        )

    return to_jsonable(result)


@router.get("/worker/{worker_id}")
def worker_reasoning(
    worker_id: int,
    db: Session = Depends(get_db),
):
    """
    Returns reasoning context for a worker.
    """
    service = get_service(db)

    result = service.build_worker_context(
        db=db,
        worker_id=worker_id,
    )

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Worker not found.",
        )

    return to_jsonable(result)


@router.get("/zone/{zone_id}")
def zone_reasoning(
    zone_id: int,
    db: Session = Depends(get_db),
):
    """
    Returns reasoning context for a zone.
    """
    service = get_service(db)

    result = service.build_zone_context(
        db=db,
        zone_id=zone_id,
    )

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Zone not found.",
        )

    return to_jsonable(result)