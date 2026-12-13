"""Builds the relationship graph (zones, machines, sensors, people, permits, incidents)
from the relational data, for the knowledge-graph view."""
from __future__ import annotations

from typing import Any

from sqlalchemy.orm import Session

from backend.app.models.incident import Incident
from backend.app.models.machine import Machine
from backend.app.models.permit import Permit
from backend.app.models.worker import Worker
from backend.app.models.zone import Zone
from backend.app.services.risk_service import sensor_over_limit


def build_graph(db: Session) -> dict[str, list[dict[str, Any]]]:
    nodes: list[dict[str, Any]] = []
    edges: list[dict[str, Any]] = []

    def node(node_id, kind, label, properties, alert=False):
        nodes.append({"id": node_id, "type": kind, "label": label, "properties": properties, "alert": alert})

    def edge(source, target, label):
        edges.append({"id": f"{source}->{target}", "source": source, "target": target, "label": label})

    for zone in db.query(Zone).all():
        node(f"zone-{zone.zone_id}", "zone", zone.zone_name,
             {"Building": zone.building, "Floor": zone.floor, "Risk level": zone.risk_level.value},
             alert=zone.risk_level.value == "CRITICAL")

    for machine in db.query(Machine).all():
        node(f"machine-{machine.machine_id}", "machine", machine.machine_code,
             {"Name": machine.name, "Category": machine.category, "Status": machine.status.value})
        edge(f"machine-{machine.machine_id}", f"zone-{machine.zone_id}", "located in")
        for sensor in machine.sensors:
            over = sensor_over_limit(machine, sensor) is not None
            node(f"sensor-{sensor.sensor_id}", "sensor", f"{machine.machine_code} {sensor.sensor_type}",
                 {"Reading": f"{sensor.last_reading:g} {sensor.unit}", "Status": sensor.status.value,
                  "Above limit": "Yes" if over else "No"}, alert=over)
            edge(f"sensor-{sensor.sensor_id}", f"machine-{machine.machine_id}", "monitors")

    for worker in db.query(Worker).all():
        node(f"worker-{worker.worker_id}", "worker", worker.name,
             {"Role": worker.designation, "Department": worker.department, "Status": worker.status.value})
        edge(f"worker-{worker.worker_id}", f"zone-{worker.zone_id}", "works in")

    for permit in db.query(Permit).all():
        node(f"permit-{permit.permit_id}", "permit", permit.permit_number,
             {"Type": permit.permit_type.value, "Status": permit.status.value, "Work": permit.description})
        edge(f"permit-{permit.permit_id}", f"zone-{permit.zone_id}", "applies to")
        edge(f"permit-{permit.permit_id}", f"worker-{permit.worker_id}", "held by")

    for incident in db.query(Incident).all():
        node(f"incident-{incident.incident_id}", "incident", f"INC-{incident.incident_id}",
             {"Title": incident.title, "Severity": incident.severity.value, "Status": incident.status.value},
             alert=incident.severity.value in ("HIGH", "CRITICAL") and incident.status.value in ("OPEN", "UNDER_INVESTIGATION"))
        edge(f"incident-{incident.incident_id}", f"zone-{incident.zone_id}", "occurred in")
        edge(f"incident-{incident.incident_id}", f"worker-{incident.worker_id}", "reported by")

    return {"nodes": nodes, "edges": edges}
