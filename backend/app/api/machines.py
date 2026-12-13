from __future__ import annotations

from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.api.deps import get_db
from backend.app.models.enums import MaintenanceStatus
from backend.app.models.machine import Machine
from backend.app.models.maintenance import Maintenance
from backend.app.models.enums import SensorStatus
from backend.app.services.risk_service import _aware, SENSOR_LIMITS, sensor_over_limit
from backend.app.utils.serialize import to_jsonable

router = APIRouter(
    prefix="/machines",
    tags=["Machines"],
)


def machine_view(db: Session, machine: Machine) -> dict:
    now = datetime.now(timezone.utc)
    sensors = []
    over = unavailable = 0
    for s in machine.sensors:
        is_over = sensor_over_limit(machine, s) is not None
        over += is_over
        unavailable += s.status in (SensorStatus.OFFLINE, SensorStatus.FAULT)
        sensors.append(
            {
                "type": s.sensor_type,
                "reading": s.last_reading,
                "unit": s.unit,
                "status": s.status.value,
                "limit": SENSOR_LIMITS.get((machine.category, s.sensor_type)),
                "over_limit": is_over,
            }
        )
    tasks = (
        db.query(Maintenance)
        .filter(
            Maintenance.machine_id == machine.machine_id,
            Maintenance.status != MaintenanceStatus.COMPLETED,
        )
        .all()
    )
    overdue_tasks = sum(
        1 for t in tasks if t.status == MaintenanceStatus.PENDING and _aware(t.scheduled_at) < now
    )
    service_overdue = _aware(machine.next_service) < now
    health = max(0, 100 - 25 * over - 15 * unavailable - 10 * overdue_tasks - 5 * service_overdue)
    data = to_jsonable(machine)
    data.update(
        {
            "zone_name": machine.zone.zone_name,
            "sensors": sensors,
            "open_maintenance": len(tasks),
            "overdue_maintenance": overdue_tasks,
            "service_overdue": service_overdue,
            "health": health,
        }
    )
    return data


@router.get("/")
def list_machines(db: Session = Depends(get_db)):
    machines = db.query(Machine).order_by(Machine.machine_code).all()
    return [machine_view(db, m) for m in machines]


@router.get("/{machine_id}")
def get_machine(machine_id: int, db: Session = Depends(get_db)):
    machine = db.get(Machine, machine_id)
    if machine is None:
        raise HTTPException(status_code=404, detail="Machine not found.")
    return machine_view(db, machine)
