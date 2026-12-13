from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from backend.app.api.deps import get_db
from backend.app.api.schemas import PermitCreate, PermitUpdate
from backend.app.models.permit import Permit
from backend.app.models.worker import Worker
from backend.app.models.zone import Zone
from backend.app.services.permit_service import permit_service
from backend.app.utils.serialize import to_jsonable

router = APIRouter(
    prefix="/permits",
    tags=["Permits"],
)


def _get_or_404(db: Session, permit_id: int) -> Permit:
    permit = permit_service.get_permit(db, permit_id)
    if permit is None:
        raise HTTPException(status_code=404, detail="Permit not found.")
    return permit


def _check_refs(db: Session, worker_id, zone_id) -> None:
    if worker_id is not None and db.get(Worker, worker_id) is None:
        raise HTTPException(status_code=422, detail=f"worker_id {worker_id} does not exist.")
    if zone_id is not None and db.get(Zone, zone_id) is None:
        raise HTTPException(status_code=422, detail=f"zone_id {zone_id} does not exist.")


@router.get("/health")
def health():
    return {"status": "healthy", "service": "Permits"}


@router.get("/")
def get_all_permits(db: Session = Depends(get_db)):
    return to_jsonable(permit_service.get_all(db))


@router.get("/worker/{worker_id}")
def get_permits_for_worker(worker_id: int, db: Session = Depends(get_db)):
    return to_jsonable(permit_service.get_worker_permits(db, worker_id))


@router.get("/status/{status_name}")
def get_permits_by_status(status_name: str, db: Session = Depends(get_db)):
    wanted = status_name.upper()
    return to_jsonable([p for p in permit_service.get_all(db) if p.status.value == wanted])


@router.get("/{permit_id}")
def get_permit(permit_id: int, db: Session = Depends(get_db)):
    return to_jsonable(_get_or_404(db, permit_id))


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_permit(payload: PermitCreate, db: Session = Depends(get_db)):
    _check_refs(db, payload.worker_id, payload.zone_id)
    if permit_service.get_permit_number(db, payload.permit_number) is not None:
        raise HTTPException(status_code=409, detail="Permit number already exists.")
    return to_jsonable(permit_service.create(db, Permit(**payload.model_dump())))


@router.put("/{permit_id}")
def update_permit(permit_id: int, payload: PermitUpdate, db: Session = Depends(get_db)):
    permit = _get_or_404(db, permit_id)
    changes = payload.model_dump(exclude_unset=True)
    _check_refs(db, changes.get("worker_id"), changes.get("zone_id"))
    for field, value in changes.items():
        setattr(permit, field, value)
    return to_jsonable(permit_service.update(db, permit))


@router.delete("/{permit_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_permit(permit_id: int, db: Session = Depends(get_db)):
    permit_service.delete(db, _get_or_404(db, permit_id))
