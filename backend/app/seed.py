"""Demo data for Project_CONTEXT.

Loads a small, self-consistent factory scenario so the dashboard and the
context endpoints have something to show on first run:

    python -m backend.app.seed

The seed is idempotent: if zones already exist it does nothing.

Scenario: a hot-work permit is active in the Boiler Section while the boiler's
pressure and temperature sensors are drifting high and a maintenance task on
that machine is overdue. An incident is open in the same zone.
"""
from __future__ import annotations

from datetime import datetime, time, timedelta, timezone

from sqlalchemy.orm import Session

from backend.app.models.alert import Alert
from backend.app.models.base import Base
from backend.app.models.enums import (
    AlertStatus,
    AlertType,
    IncidentSeverity,
    IncidentStatus,
    MachineStatus,
    MaintenancePriority,
    MaintenanceStatus,
    PermitStatus,
    PermitType,
    RiskLevel,
    SensorStatus,
    WorkerStatus,
)
from backend.app.models.incident import Incident
from backend.app.models.machine import Machine
from backend.app.models.maintenance import Maintenance
from backend.app.models.permit import Permit
from backend.app.models.sensor import Sensor
from backend.app.models.shift import Shift
from backend.app.models.worker import Worker
from backend.app.models.zone import Zone


def seed_demo_data(db: Session) -> dict[str, int]:
    """Insert the demo scenario. Returns row counts, or {} if data already exists."""
    if db.query(Zone).count() > 0:
        return {}

    now = datetime.now(timezone.utc)

    shifts = [
        Shift(shift_name="Morning", start_time=time(6, 0), end_time=time(14, 0)),
        Shift(shift_name="Evening", start_time=time(14, 0), end_time=time(22, 0)),
        Shift(shift_name="Night", start_time=time(22, 0), end_time=time(6, 0)),
    ]
    zones = [
        Zone(zone_name="Boiler Section", building="Plant A", floor="G", risk_level=RiskLevel.CRITICAL),
        Zone(zone_name="Production Line", building="Plant A", floor="1", risk_level=RiskLevel.MEDIUM),
        Zone(zone_name="Packaging Unit", building="Plant B", floor="1", risk_level=RiskLevel.LOW),
        Zone(zone_name="Electrical Grid", building="Plant A", floor="B1", risk_level=RiskLevel.HIGH),
    ]
    db.add_all(shifts + zones)
    db.flush()
    morning, evening, night = shifts
    boiler, line, packaging, grid = zones

    names = [
        ("Aarav Sharma", "Operations", "Boiler Operator", morning, boiler),
        ("Priya Nair", "Maintenance", "Maintenance Engineer", morning, boiler),
        ("Rohan Verma", "Safety", "Safety Officer", morning, line),
        ("Meera Iyer", "Operations", "Line Supervisor", morning, line),
        ("Karan Patel", "Maintenance", "Electrician", evening, grid),
        ("Sneha Reddy", "Operations", "Packaging Lead", evening, packaging),
        ("Vikram Singh", "Maintenance", "Welder", evening, boiler),
        ("Ananya Das", "Safety", "Safety Officer", night, grid),
        ("Rahul Menon", "Operations", "Line Operator", night, line),
        ("Divya Joshi", "Operations", "Packaging Operator", morning, packaging),
    ]
    workers = [
        Worker(
            employee_code=f"EMP{100 + i}",
            name=name,
            department=dept,
            designation=role,
            phone=f"98765{43210 + i}",
            email=f"{name.lower().replace(' ', '.')}@example.com",
            status=WorkerStatus.ACTIVE,
            shift_id=shift.shift_id,
            zone_id=zone.zone_id,
        )
        for i, (name, dept, role, shift, zone) in enumerate(names)
    ]
    db.add_all(workers)
    db.flush()
    operator, engineer, safety, supervisor, electrician, _, welder, *_ = workers

    def machine(code, name, category, maker, status, zone, service_days_ago, next_in_days):
        return Machine(
            machine_code=code,
            name=name,
            category=category,
            manufacturer=maker,
            status=status,
            zone_id=zone.zone_id,
            last_service=now - timedelta(days=service_days_ago),
            next_service=now + timedelta(days=next_in_days),
        )

    machines = [
        machine("BLR-01", "Main Steam Boiler", "Boiler", "Thermax", MachineStatus.ACTIVE, boiler, 150, -10),
        machine("PMP-02", "Feedwater Pump", "Pump", "KSB", MachineStatus.ACTIVE, boiler, 40, 50),
        machine("CNV-03", "Assembly Conveyor", "Conveyor", "Siemens", MachineStatus.ACTIVE, line, 30, 60),
        machine("CMP-04", "Air Compressor", "Compressor", "Atlas Copco", MachineStatus.ACTIVE, line, 75, 15),
        machine("PKG-05", "Packaging Robot", "Robot", "ABB", MachineStatus.ACTIVE, packaging, 20, 70),
        machine("PKG-06", "Labelling Unit", "Labeller", "Krones", MachineStatus.OFFLINE, packaging, 90, 5),
        machine("TRF-07", "Main Transformer", "Transformer", "Schneider", MachineStatus.ACTIVE, grid, 100, 80),
        machine("GEN-08", "Standby Generator", "Generator", "Cummins", MachineStatus.MAINTENANCE, grid, 12, 30),
    ]
    db.add_all(machines)
    db.flush()
    boiler_m, pump, conveyor, compressor, robot, labeller, transformer, generator = machines

    sensor_rows = [
        (boiler_m, "Temperature", SensorStatus.ACTIVE, 438.0, "°C"),
        (boiler_m, "Pressure", SensorStatus.ACTIVE, 14.6, "bar"),
        (pump, "Vibration", SensorStatus.ACTIVE, 3.1, "mm/s"),
        (conveyor, "Motor current", SensorStatus.ACTIVE, 11.8, "A"),
        (compressor, "Temperature", SensorStatus.ACTIVE, 82.5, "°C"),
        (compressor, "Pressure", SensorStatus.ACTIVE, 7.4, "bar"),
        (robot, "Vibration", SensorStatus.ACTIVE, 1.2, "mm/s"),
        (labeller, "Motor current", SensorStatus.OFFLINE, 0.0, "A"),
        (transformer, "Oil temperature", SensorStatus.ACTIVE, 71.0, "°C"),
        (generator, "Fuel level", SensorStatus.ACTIVE, 64.0, "%"),
    ]
    db.add_all(
        Sensor(machine_id=m.machine_id, sensor_type=t, status=s, last_reading=v, unit=u)
        for m, t, s, v, u in sensor_rows
    )

    permits = [
        Permit(
            permit_number="HW-2041", permit_type=PermitType.HOT_WORK, status=PermitStatus.APPROVED,
            description="Welding repair on steam line flange near the main boiler.",
            issued_at=now - timedelta(hours=2), expires_at=now + timedelta(hours=4),
            worker_id=welder.worker_id, zone_id=boiler.zone_id,
        ),
        Permit(
            permit_number="CS-1187", permit_type=PermitType.CONFINED_SPACE, status=PermitStatus.PENDING,
            description="Inspection inside the feedwater tank.",
            issued_at=now, expires_at=now + timedelta(hours=3),
            worker_id=engineer.worker_id, zone_id=boiler.zone_id,
        ),
        Permit(
            permit_number="EL-0932", permit_type=PermitType.ELECTRICAL, status=PermitStatus.APPROVED,
            description="Breaker panel inspection on the main transformer feed.",
            issued_at=now - timedelta(hours=1), expires_at=now + timedelta(hours=5),
            worker_id=electrician.worker_id, zone_id=grid.zone_id,
        ),
        Permit(
            permit_number="HT-0554", permit_type=PermitType.HEIGHT_WORK, status=PermitStatus.CLOSED,
            description="Roof access to replace a conveyor sensor mount.",
            issued_at=now - timedelta(days=2), expires_at=now - timedelta(days=2) + timedelta(hours=6),
            worker_id=supervisor.worker_id, zone_id=line.zone_id,
        ),
    ]
    db.add_all(permits)

    db.add_all([
        Maintenance(
            title="Boiler safety valve inspection", description="Quarterly inspection is overdue.",
            priority=MaintenancePriority.CRITICAL, status=MaintenanceStatus.PENDING,
            scheduled_at=now - timedelta(days=10), machine_id=boiler_m.machine_id,
        ),
        Maintenance(
            title="Feedwater pump bearing check", description="Routine vibration follow-up.",
            priority=MaintenancePriority.MEDIUM, status=MaintenanceStatus.PENDING,
            scheduled_at=now + timedelta(days=7), machine_id=pump.machine_id,
        ),
        Maintenance(
            title="Generator load test", description="Annual load test in progress.",
            priority=MaintenancePriority.HIGH, status=MaintenanceStatus.IN_PROGRESS,
            scheduled_at=now - timedelta(hours=3), machine_id=generator.machine_id,
        ),
        Maintenance(
            title="Labeller motor replacement", description="Motor failed; unit offline.",
            priority=MaintenancePriority.HIGH, status=MaintenanceStatus.PENDING,
            scheduled_at=now + timedelta(days=1), machine_id=labeller.machine_id,
        ),
    ])

    db.add_all([
        Incident(
            title="Steam leak near welding work",
            description="Operator reported a small steam leak at the flange while hot work was under way.",
            severity=IncidentSeverity.HIGH, status=IncidentStatus.UNDER_INVESTIGATION,
            occurred_at=now - timedelta(minutes=40), worker_id=operator.worker_id, zone_id=boiler.zone_id,
        ),
        Incident(
            title="Compressor over-temperature trip",
            description="Compressor tripped on high temperature and restarted after cooling.",
            severity=IncidentSeverity.MEDIUM, status=IncidentStatus.RESOLVED,
            occurred_at=now - timedelta(days=1), worker_id=supervisor.worker_id, zone_id=line.zone_id,
        ),
        Incident(
            title="Missing PPE in packaging area",
            description="Worker observed without gloves near the labelling unit.",
            severity=IncidentSeverity.LOW, status=IncidentStatus.CLOSED,
            occurred_at=now - timedelta(days=3), worker_id=safety.worker_id, zone_id=packaging.zone_id,
        ),
    ])

    db.add_all([
        Alert(
            title="Boiler pressure above normal",
            description="Pressure sensor on BLR-01 reads 14.6 bar while hot work is permitted nearby.",
            alert_type=AlertType.CONTEXT, status=AlertStatus.ACTIVE,
            created_by_worker_id=safety.worker_id, generated_at=now - timedelta(minutes=35),
        ),
        Alert(
            title="Overdue safety valve inspection",
            description="BLR-01 safety valve inspection was due 10 days ago.",
            alert_type=AlertType.MAINTENANCE, status=AlertStatus.ACTIVE,
            created_by_worker_id=engineer.worker_id, generated_at=now - timedelta(days=1),
        ),
        Alert(
            title="Labeller sensor offline",
            description="Motor current sensor on PKG-06 has stopped reporting.",
            alert_type=AlertType.SENSOR, status=AlertStatus.ACKNOWLEDGED,
            created_by_worker_id=supervisor.worker_id, generated_at=now - timedelta(hours=6),
        ),
    ])

    db.commit()
    return {
        "shifts": db.query(Shift).count(),
        "zones": db.query(Zone).count(),
        "workers": db.query(Worker).count(),
        "machines": db.query(Machine).count(),
        "sensors": db.query(Sensor).count(),
        "permits": db.query(Permit).count(),
        "maintenance": db.query(Maintenance).count(),
        "incidents": db.query(Incident).count(),
        "alerts": db.query(Alert).count(),
    }


def main() -> None:
    from backend.app.db.postgres import SessionLocal, engine

    Base.metadata.create_all(bind=engine)
    with SessionLocal() as db:
        counts = seed_demo_data(db)
    if counts:
        print("Seeded demo data:", ", ".join(f"{k}={v}" for k, v in counts.items()))
    else:
        print("Database already has data; nothing to do.")


if __name__ == "__main__":
    main()
