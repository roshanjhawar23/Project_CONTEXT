from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.api.deps import get_db
from backend.app.services.context_service import ContextService
from backend.app.utils.serialize import to_jsonable

router = APIRouter(
    prefix="/decision",
    tags=["Decision Engine"],
)


def get_service(db: Session) -> ContextService:
    return ContextService()


@router.get("/health")
def health():
    """
    Decision Engine health check.
    """
    return {
        "status": "healthy",
        "service": "Decision Engine",
    }


@router.get("/dashboard")
def dashboard_decision(
    db: Session = Depends(get_db),
):
    """
    Returns dashboard context for decision support.
    """
    service = get_service(db)
    return service.build_dashboard_context(db)


@router.get("/machine/{machine_id}")
def machine_decision(
    machine_id: int,
    db: Session = Depends(get_db),
):
    """
    Decision support context for a machine.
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


@router.get("/zone/{zone_id}")
def zone_decision(
    zone_id: int,
    db: Session = Depends(get_db),
):
    """
    Decision support context for a zone.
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


@router.get("/worker/{worker_id}")
def worker_decision(
    worker_id: int,
    db: Session = Depends(get_db),
):
    """
    Decision support context for a worker.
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