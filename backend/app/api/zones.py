from __future__ import annotations

from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.api.deps import get_db
from backend.app.models.enums import IncidentStatus, PermitStatus
from backend.app.models.incident import Incident
from backend.app.models.machine import Machine
from backend.app.models.permit import Permit
from backend.app.models.worker import Worker
from backend.app.models.zone import Zone
from backend.app.services.risk_service import _aware, analyze_zone, safety_score, zone_status
from backend.app.utils.serialize import to_jsonable

router = APIRouter(
    prefix="/zones",
    tags=["Zones"],
)


def zone_view(db: Session, zone: Zone) -> dict:
    now = datetime.now(timezone.utc)
    findings = analyze_zone(db, zone, now)
    permits = (
        db.query(Permit)
        .filter(Permit.zone_id == zone.zone_id, Permit.status == PermitStatus.APPROVED)
        .all()
    )
    open_statuses = (IncidentStatus.OPEN, IncidentStatus.UNDER_INVESTIGATION)
    data = to_jsonable(zone)
    data.update(
        {
            "workers": db.query(Worker).filter(Worker.zone_id == zone.zone_id).count(),
            "machines": db.query(Machine).filter(Machine.zone_id == zone.zone_id).count(),
            "active_permits": sum(1 for p in permits if _aware(p.expires_at) > now),
            "open_incidents": db.query(Incident)
            .filter(Incident.zone_id == zone.zone_id, Incident.status.in_(open_statuses))
            .count(),
            "status": zone_status(findings),
            "safety": safety_score(findings),
            "findings": findings,
        }
    )
    return data


@router.get("/")
def list_zones(db: Session = Depends(get_db)):
    return [zone_view(db, z) for z in db.query(Zone).order_by(Zone.zone_id).all()]


@router.get("/{zone_id}")
def get_zone(zone_id: int, db: Session = Depends(get_db)):
    zone = db.get(Zone, zone_id)
    if zone is None:
        raise HTTPException(status_code=404, detail="Zone not found.")
    return zone_view(db, zone)
