"""Builds the context around an incident: what else was going on in the zone."""
from __future__ import annotations

from typing import Any

from sqlalchemy.orm import Session

from backend.app.models.incident import Incident
from backend.app.models.machine import Machine
from backend.app.models.maintenance import Maintenance
from backend.app.models.permit import Permit
from backend.app.models.worker import Worker
from backend.app.models.zone import Zone
from backend.app.services.risk_service import _aware, analyze_zone, sensor_over_limit, SENSOR_LIMITS
from backend.app.utils.serialize import to_jsonable


def incident_view(db: Session, incident: Incident) -> dict[str, Any]:
    data = to_jsonable(incident)
    zone = db.get(Zone, incident.zone_id)
    worker = db.get(Worker, incident.worker_id)
    data["code"] = f"INC-{incident.incident_id}"
    data["zone_name"] = zone.zone_name if zone else None
    data["reported_by"] = worker.name if worker else None
    data["team"] = worker.department if worker else None
    return data


def build_investigation(db: Session, incident: Incident) -> dict[str, Any]:
    zone = db.get(Zone, incident.zone_id)
    worker = db.get(Worker, incident.worker_id)
    findings = analyze_zone(db, zone)

    permits = (
        db.query(Permit).filter(Permit.zone_id == zone.zone_id).order_by(Permit.issued_at).all()
    )
    machines = db.query(Machine).filter(Machine.zone_id == zone.zone_id).all()
    workers = db.query(Worker).filter(Worker.zone_id == zone.zone_id).all()

    machine_views = []
    timeline = [
        {
            "time": _aware(incident.occurred_at),
            "kind": "incident",
            "title": incident.title,
            "detail": incident.description,
        }
    ]
    for permit in permits:
        timeline.append(
            {
                "time": _aware(permit.issued_at),
                "kind": "permit",
                "title": f"Permit {permit.permit_number} issued ({permit.permit_type.value.replace('_', ' ').title()})",
                "detail": f"{permit.description} Status: {permit.status.value}.",
            }
        )

    for machine in machines:
        tasks = db.query(Maintenance).filter(Maintenance.machine_id == machine.machine_id).all()
        for task in tasks:
            timeline.append(
                {
                    "time": _aware(task.scheduled_at),
                    "kind": "maintenance",
                    "title": f"{machine.machine_code}: {task.title}",
                    "detail": f"{task.description} Status: {task.status.value}.",
                }
            )
        machine_views.append(
            {
                "machine_id": machine.machine_id,
                "machine_code": machine.machine_code,
                "name": machine.name,
                "status": machine.status.value,
                "sensors": [
                    {
                        "type": s.sensor_type,
                        "reading": s.last_reading,
                        "unit": s.unit,
                        "status": s.status.value,
                        "limit": SENSOR_LIMITS.get((machine.category, s.sensor_type)),
                        "over_limit": sensor_over_limit(machine, s) is not None,
                    }
                    for s in machine.sensors
                ],
                "maintenance": [to_jsonable(t) for t in tasks],
            }
        )

    timeline.sort(key=lambda event: event["time"])

    if findings:
        summary = (
            f"{len(findings)} contributing factor(s) found in {zone.zone_name}. "
            f"Most severe: {findings[0]['title']}."
        )
    else:
        summary = f"No correlated risk factors found in {zone.zone_name}."

    return to_jsonable(
        {
            "incident": incident_view(db, incident),
            "zone": zone,
            "reported_by": worker,
            "summary": summary,
            "findings": findings,
            "permits": permits,
            "machines": machine_views,
            "workers_in_zone": [{"worker_id": w.worker_id, "name": w.name, "designation": w.designation} for w in workers],
            "timeline": timeline,
        }
    )
