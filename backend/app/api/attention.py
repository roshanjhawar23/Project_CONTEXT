from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.app.api.deps import get_db
from backend.app.services.context_service import ContextService
from backend.app.utils.serialize import to_jsonable

router = APIRouter(
    prefix="/attention",
    tags=["Attention Engine"],
)


def get_service(db: Session) -> ContextService:
    return ContextService()


@router.get("/health")
def health():
    """
    Attention Engine health check.
    """
    return {
        "status": "healthy",
        "service": "Attention Engine",
    }


@router.get("/dashboard")
def dashboard_attention(
    db: Session = Depends(get_db),
):
    """
    Dashboard view used by the Attention Engine.
    """
    service = get_service(db)
    return service.build_dashboard_context(db)


@router.get("/machine/{machine_id}")
def machine_attention(
    machine_id: int,
    db: Session = Depends(get_db),
):
    """
    Attention information for a machine.
    """
    service = get_service(db)
    return service.build_machine_context(
        db=db,
        machine_id=machine_id,
    )


@router.get("/worker/{worker_id}")
def worker_attention(
    worker_id: int,
    db: Session = Depends(get_db),
):
    """
    Attention information for a worker.
    """
    service = get_service(db)
    return service.build_worker_context(
        db=db,
        worker_id=worker_id,
    )


@router.get("/zone/{zone_id}")
def zone_attention(
    zone_id: int,
    db: Session = Depends(get_db),
):
    """
    Attention information for a zone.
    """
    service = get_service(db)
    return service.build_zone_context(
        db=db,
        zone_id=zone_id,
    )