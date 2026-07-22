from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List, Optional, Union


# ==========================================================
# Core Unified Operational Schema (UOS)
# Every dataset is transformed into these objects.
# ==========================================================


@dataclass
class Machine:
    machine_id: str
    machine_name: Optional[str] = None
    machine_type: Optional[str] = None
    manufacturer: Optional[str] = None
    zone: Optional[str] = None
    status: str = "ACTIVE"
    criticality: str = "MEDIUM"

    # Provenance
    source_dataset: Optional[str] = None
    source_row: Optional[int] = None


@dataclass
class SensorReading:
    machine_id: str
    sensor_name: str
    sensor_value: float
    unit: str
    timestamp: Optional[datetime] = None
    quality: str = "GOOD"

    # Provenance
    source_dataset: Optional[str] = None
    source_row: Optional[int] = None


@dataclass
class OperatingCondition:
    machine_id: str
    condition_name: str
    condition_value: Union[str, float]
    timestamp: Optional[datetime] = None

    # Provenance
    source_dataset: Optional[str] = None
    source_row: Optional[int] = None


@dataclass
class MachineHealth:
    machine_id: str
    health_score: float = 100.0
    remaining_useful_life: Optional[float] = None
    failure_probability: float = 0.0
    health_status: str = "HEALTHY"
    updated_at: datetime = field(default_factory=datetime.utcnow)

    # Provenance
    source_dataset: Optional[str] = None
    source_row: Optional[int] = None


@dataclass
class Maintenance:
    machine_id: str
    maintenance_type: str
    maintenance_status: str
    scheduled_date: Optional[datetime] = None
    completed_date: Optional[datetime] = None

    # Provenance
    source_dataset: Optional[str] = None
    source_row: Optional[int] = None


@dataclass
class Worker:
    worker_id: str
    name: str
    role: str
    department: str
    shift: str
    zone: str


@dataclass
class Permit:
    permit_id: str
    permit_type: str
    worker_id: str
    zone: str
    valid_from: Optional[datetime] = None
    valid_until: Optional[datetime] = None
    status: str = "ACTIVE"


@dataclass
class Incident:
    incident_id: str
    machine_id: str
    incident_type: str
    severity: str
    timestamp: Optional[datetime] = None
    description: Optional[str] = None

    # Provenance
    source_dataset: Optional[str] = None
    source_row: Optional[int] = None


@dataclass
class Alert:
    alert_id: str
    machine_id: str
    severity: str
    reason: str
    timestamp: Optional[datetime] = None
    resolved: bool = False

    # Provenance
    source_dataset: Optional[str] = None
    source_row: Optional[int] = None


# ==========================================================
# One imported dataset after normalization
# ==========================================================


@dataclass
class UnifiedDataset:

    machines: List[Machine] = field(default_factory=list)

    sensor_readings: List[SensorReading] = field(default_factory=list)

    operating_conditions: List[OperatingCondition] = field(default_factory=list)

    machine_health: List[MachineHealth] = field(default_factory=list)

    maintenance: List[Maintenance] = field(default_factory=list)

    incidents: List[Incident] = field(default_factory=list)

    workers: List[Worker] = field(default_factory=list)

    permits: List[Permit] = field(default_factory=list)

    alerts: List[Alert] = field(default_factory=list)

    metadata: Dict = field(default_factory=dict)