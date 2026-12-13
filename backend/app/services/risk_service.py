"""Rule-based operational risk analysis.

Each rule looks at one zone's permits, machines, sensors and maintenance and
emits a *finding* with the evidence behind it. The interesting rule is the
correlation rule: a hazardous permit is active in a zone at the same time as
equipment in that zone is reading outside its limits.

The sensor limits below are demo values for the sample scenario. In a real
plant they would come from equipment specifications.
"""
from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from sqlalchemy.orm import Session

from backend.app.models.enums import (
    MaintenancePriority,
    MaintenanceStatus,
    MachineStatus,
    PermitStatus,
    PermitType,
    RiskLevel,
    SensorStatus,
)
from backend.app.models.machine import Machine
from backend.app.models.maintenance import Maintenance
from backend.app.models.permit import Permit
from backend.app.models.sensor import Sensor
from backend.app.models.zone import Zone

# (machine category, sensor type) -> upper limit
SENSOR_LIMITS: dict[tuple[str, str], float] = {
    ("Boiler", "Temperature"): 400.0,
    ("Boiler", "Pressure"): 12.0,
    ("Compressor", "Temperature"): 90.0,
    ("Compressor", "Pressure"): 8.5,
    ("Transformer", "Oil temperature"): 85.0,
    ("Pump", "Vibration"): 7.1,
}

SEVERITY_ORDER = {"Critical": 0, "High": 1, "Medium": 2}
HAZARDOUS_PERMITS = {PermitType.HOT_WORK, PermitType.CONFINED_SPACE}
RISKY_ZONES = {RiskLevel.HIGH, RiskLevel.CRITICAL}


def _aware(value: datetime) -> datetime:
    return value if value.tzinfo else value.replace(tzinfo=timezone.utc)


def _label(value) -> str:
    return value.value.replace("_", " ").title()


def sensor_over_limit(machine: Machine, sensor: Sensor) -> float | None:
    """Return the limit if the sensor is above it, otherwise None."""
    limit = SENSOR_LIMITS.get((machine.category, sensor.sensor_type))
    if limit is not None and sensor.last_reading > limit:
        return limit
    return None


def analyze_zone(db: Session, zone: Zone, now: datetime | None = None) -> list[dict[str, Any]]:
    """Return findings for one zone, most severe first."""
    now = now or datetime.now(timezone.utc)
    findings: list[dict[str, Any]] = []

    def add(rule, severity, title, description, evidence):
        findings.append(
            {
                "id": f"{zone.zone_id}-{len(findings) + 1}",
                "rule": rule,
                "severity": severity,
                "zone_id": zone.zone_id,
                "zone": zone.zone_name,
                "title": title,
                "description": description,
                "evidence": evidence,
            }
        )

    permits = (
        db.query(Permit)
        .filter(Permit.zone_id == zone.zone_id, Permit.status == PermitStatus.APPROVED)
        .all()
    )
    active_permits = [p for p in permits if _aware(p.expires_at) > now]
    machines = db.query(Machine).filter(Machine.zone_id == zone.zone_id).all()

    over_limit = []  # (machine, sensor, limit)
    for machine in machines:
        for sensor in machine.sensors:
            limit = sensor_over_limit(machine, sensor)
            if limit is not None:
                over_limit.append((machine, sensor, limit))
            if sensor.status in (SensorStatus.OFFLINE, SensorStatus.FAULT):
                add(
                    "sensor_unavailable",
                    "Medium",
                    f"{machine.machine_code} {sensor.sensor_type.lower()} sensor {sensor.status.value.lower()}",
                    f"The {sensor.sensor_type.lower()} sensor on {machine.name} is not reporting, so its state is unknown.",
                    [f"Sensor status: {sensor.status.value}"],
                )

    for machine, sensor, limit in over_limit:
        add(
            "reading_over_limit",
            "High",
            f"{machine.machine_code} {sensor.sensor_type.lower()} above limit",
            f"{machine.name} reads {sensor.last_reading:g} {sensor.unit}; the limit is {limit:g} {sensor.unit}.",
            [f"Reading {sensor.last_reading:g} {sensor.unit} > limit {limit:g} {sensor.unit}"],
        )

    for permit in active_permits:
        if zone.risk_level in RISKY_ZONES:
            severity = "High" if permit.permit_type in HAZARDOUS_PERMITS else "Medium"
            add(
                "active_permit_in_risky_zone",
                severity,
                f"{_label(permit.permit_type)} permit {permit.permit_number} active",
                f"{permit.description} The zone is rated {zone.risk_level.value.lower()} risk.",
                [f"Permit valid until {_aware(permit.expires_at):%H:%M UTC}", f"Zone risk: {zone.risk_level.value}"],
            )

    for machine in machines:
        tasks = (
            db.query(Maintenance)
            .filter(
                Maintenance.machine_id == machine.machine_id,
                Maintenance.status == MaintenanceStatus.PENDING,
            )
            .all()
        )
        for task in tasks:
            if _aware(task.scheduled_at) < now:
                days = (now - _aware(task.scheduled_at)).days
                severe = task.priority in (MaintenancePriority.CRITICAL, MaintenancePriority.HIGH)
                add(
                    "maintenance_overdue",
                    "High" if severe else "Medium",
                    f"{machine.machine_code}: {task.title.lower()} overdue",
                    f"{task.description} It was scheduled {days} day(s) ago.",
                    [f"Priority: {task.priority.value}", f"Scheduled {_aware(task.scheduled_at):%Y-%m-%d}"],
                )
        if _aware(machine.next_service) < now and machine.status != MachineStatus.OFFLINE:
            add(
                "service_overdue",
                "Medium",
                f"{machine.machine_code} past its service date",
                f"{machine.name} was due for service on {_aware(machine.next_service):%Y-%m-%d}.",
                [f"Last service {_aware(machine.last_service):%Y-%m-%d}"],
            )

    hot_permits = [p for p in active_permits if p.permit_type == PermitType.HOT_WORK]
    if hot_permits and over_limit:
        permit = hot_permits[0]
        machine, sensor, limit = over_limit[0]
        add(
            "hot_work_near_abnormal_equipment",
            "Critical",
            "Hot work while equipment is outside limits",
            (
                f"Hot-work permit {permit.permit_number} is active in {zone.zone_name} while "
                f"{machine.machine_code} {sensor.sensor_type.lower()} reads {sensor.last_reading:g} {sensor.unit} "
                f"(limit {limit:g}). Consider pausing the work until the readings are back in range."
            ),
            [
                f"Permit {permit.permit_number} ({_label(permit.permit_type)}) approved and unexpired",
                f"{machine.machine_code} {sensor.sensor_type}: {sensor.last_reading:g} {sensor.unit} > {limit:g}",
            ],
        )

    findings.sort(key=lambda f: SEVERITY_ORDER[f["severity"]])
    return findings


def zone_status(findings: list[dict[str, Any]]) -> str:
    severities = {f["severity"] for f in findings}
    if "Critical" in severities:
        return "Critical"
    if "High" in severities:
        return "Warning"
    if "Medium" in severities:
        return "Monitoring"
    return "Healthy"


def safety_score(findings: list[dict[str, Any]]) -> int:
    penalty = {"Critical": 25, "High": 12, "Medium": 5}
    return max(0, 100 - sum(penalty[f["severity"]] for f in findings))


def analyze_all(db: Session) -> dict[int, list[dict[str, Any]]]:
    return {zone.zone_id: analyze_zone(db, zone) for zone in db.query(Zone).all()}
