from datetime import datetime

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.app.api.deps import get_db
from backend.app.models.enums import IncidentStatus
from backend.app.models.machine import Machine
from backend.app.models.zone import Zone
from backend.app.repositories.alert_repository import alert_repository
from backend.app.repositories.incident_repository import incident_repository
from backend.app.repositories.machine_repository import machine_repository
from backend.app.repositories.permit_repository import permit_repository
from backend.app.repositories.worker_repository import worker_repository
from backend.app.repositories.zone_repository import zone_repository
from backend.app.services.investigation_service import incident_view
from backend.app.services.risk_service import SEVERITY_ORDER, analyze_zone, safety_score, zone_status
from backend.app.models.enums import MachineStatus

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"],
)

STATUS_LABEL = {
    IncidentStatus.OPEN: "Open",
    IncidentStatus.UNDER_INVESTIGATION: "Investigating",
    IncidentStatus.RESOLVED: "Resolved",
    IncidentStatus.CLOSED: "Resolved",
}


@router.get("/")
def get_dashboard(db: Session = Depends(get_db)):
    """Counts, per-zone health and insights computed from the stored data."""
    zones = db.query(Zone).order_by(Zone.zone_id).all()
    per_zone = {z.zone_id: analyze_zone(db, z) for z in zones}

    system_health, metrics, all_findings = [], [], []
    for zone in zones:
        findings = per_zone[zone.zone_id]
        all_findings.extend(findings)
        machines = db.query(Machine).filter(Machine.zone_id == zone.zone_id).all()
        running = sum(1 for m in machines if m.status == MachineStatus.ACTIVE)
        system_health.append({"system": zone.zone_name, "status": zone_status(findings)})
        metrics.append(
            {
                "name": zone.zone_name,
                "utilization": round(100 * running / len(machines)) if machines else 0,
                "safety": safety_score(findings),
            }
        )

    all_findings.sort(key=lambda f: SEVERITY_ORDER[f["severity"]])
    insights = [
        {
            "id": index + 1,
            "title": f["title"],
            "description": f["description"],
            "severity": "High" if f["severity"] == "Critical" else f["severity"],
        }
        for index, f in enumerate(all_findings[:5])
    ]

    recent = sorted(incident_repository.get_all(db), key=lambda i: i.occurred_at, reverse=True)[:5]
    recent_incidents = []
    for incident in recent:
        view = incident_view(db, incident)
        recent_incidents.append(
            {
                "id": view["code"],
                "incident_id": incident.incident_id,
                "severity": incident.severity.value.title(),
                "location": view["zone_name"],
                "status": STATUS_LABEL[incident.status],
                "timestamp": f"{incident.occurred_at:%d %b • %H:%M}",
                "assignedTeam": view["team"],
            }
        )

    return {
        "workers": worker_repository.count(db),
        "machines": machine_repository.count(db),
        "zones": zone_repository.count(db),
        "permits": permit_repository.count(db),
        "alerts": alert_repository.count(db),
        "incidents": incident_repository.count(db),
        "system_health": system_health,
        "insights": insights,
        "metrics": metrics,
        "recent_incidents": recent_incidents,
    }
