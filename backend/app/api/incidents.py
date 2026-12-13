from __future__ import annotations

from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from backend.app.api.deps import get_db
from backend.app.api.schemas import IncidentCreate, IncidentUpdate
from backend.app.models.incident import Incident
from backend.app.models.machine import Machine
from backend.app.models.worker import Worker
from backend.app.models.zone import Zone
from backend.app.services.incident_service import incident_service
from backend.app.services.investigation_service import build_investigation, incident_view

router = APIRouter(
    prefix="/incidents",
    tags=["Incidents"],
)


def _get_or_404(db: Session, incident_id: int) -> Incident:
    incident = incident_service.get_incident(db, incident_id)
    if incident is None:
        raise HTTPException(status_code=404, detail="Incident not found.")
    return incident


def _check_refs(db: Session, worker_id, zone_id) -> None:
    if worker_id is not None and db.get(Worker, worker_id) is None:
        raise HTTPException(status_code=422, detail=f"worker_id {worker_id} does not exist.")
    if zone_id is not None and db.get(Zone, zone_id) is None:
        raise HTTPException(status_code=422, detail=f"zone_id {zone_id} does not exist.")


@router.get("/")
def get_all_incidents(db: Session = Depends(get_db)):
    """All incidents, newest first."""
    incidents = sorted(incident_service.get_all(db), key=lambda i: i.occurred_at, reverse=True)
    return [incident_view(db, i) for i in incidents]


@router.get("/machine/{machine_id}")
def get_incidents_for_machine(machine_id: int, db: Session = Depends(get_db)):
    """Incidents in the zone where the machine is installed."""
    machine = db.get(Machine, machine_id)
    if machine is None:
        raise HTTPException(status_code=404, detail="Machine not found.")
    return [incident_view(db, i) for i in incident_service.get_zone_incidents(db, machine.zone_id)]


@router.get("/severity/{severity}")
def get_incidents_by_severity(severity: str, db: Session = Depends(get_db)):
    return [
        incident_view(db, i)
        for i in incident_service.get_all(db)
        if i.severity.value == severity.upper()
    ]


@router.get("/{incident_id}")
def get_incident(incident_id: int, db: Session = Depends(get_db)):
    return incident_view(db, _get_or_404(db, incident_id))


@router.get("/{incident_id}/investigation")
def investigate_incident(incident_id: int, db: Session = Depends(get_db)):
    """The incident with the context around it: permits, equipment readings,
    maintenance, people, a timeline and the rule-based findings."""
    return build_investigation(db, _get_or_404(db, incident_id))


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_incident(payload: IncidentCreate, db: Session = Depends(get_db)):
    _check_refs(db, payload.worker_id, payload.zone_id)
    data = payload.model_dump()
    data["occurred_at"] = data["occurred_at"] or datetime.now(timezone.utc)
    return incident_view(db, incident_service.create(db, Incident(**data)))


@router.put("/{incident_id}")
def update_incident(incident_id: int, payload: IncidentUpdate, db: Session = Depends(get_db)):
    incident = _get_or_404(db, incident_id)
    changes = payload.model_dump(exclude_unset=True)
    _check_refs(db, changes.get("worker_id"), changes.get("zone_id"))
    for field, value in changes.items():
        setattr(incident, field, value)
    return incident_view(db, incident_service.update(db, incident))


@router.delete("/{incident_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_incident(incident_id: int, db: Session = Depends(get_db)):
    incident_service.delete(db, _get_or_404(db, incident_id))
