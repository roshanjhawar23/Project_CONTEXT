from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.api.deps import get_db
from backend.app.services.context_service import ContextService

router = APIRouter(
    prefix="/context",
    tags=["Context"],
)


def get_service(db: Session) -> ContextService:
    return ContextService(db)


@router.get("/health")
def health():
    """
    Context API health check.
    """
    return {
        "status": "healthy",
        "service": "Context Engine",
    }


@router.get("/dashboard")
def dashboard_context(
    db: Session = Depends(get_db),
):
    """
    Returns the complete operational dashboard context.
    """
    service = get_service(db)
    return service.build_dashboard_context(db)


@router.get("/machine/{machine_id}")
def machine_context(
    machine_id: int,
    db: Session = Depends(get_db),
):
    """
    Returns operational context for a machine.
    """
    service = get_service(db)

    context = service.build_machine_context(
        db=db,
        machine_id=machine_id,
    )

    if context is None:
        raise HTTPException(
            status_code=404,
            detail="Machine context not found.",
        )

    return context


@router.get("/zone/{zone_id}")
def zone_context(
    zone_id: int,
    db: Session = Depends(get_db),
):
    """
    Returns operational context for a zone.
    """
    service = get_service(db)

    context = service.build_zone_context(
        db=db,
        zone_id=zone_id,
    )

    if context is None:
        raise HTTPException(
            status_code=404,
            detail="Zone context not found.",
        )

    return context


@router.get("/worker/{worker_id}")
def worker_context(
    worker_id: int,
    db: Session = Depends(get_db),
):
    """
    Returns operational context for a worker.
    """
    service = get_service(db)

    context = service.build_worker_context(
        db=db,
        worker_id=worker_id,
    )

    if context is None:
        raise HTTPException(
            status_code=404,
            detail="Worker context not found.",
        )

    return context