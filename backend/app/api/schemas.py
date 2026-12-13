"""Request bodies for the write endpoints."""
from __future__ import annotations

from datetime import datetime
from typing import Optional

from pydantic import BaseModel

from backend.app.models.enums import (
    IncidentSeverity,
    IncidentStatus,
    PermitStatus,
    PermitType,
)


class IncidentCreate(BaseModel):
    title: str
    description: str
    severity: IncidentSeverity
    status: IncidentStatus = IncidentStatus.OPEN
    occurred_at: Optional[datetime] = None
    worker_id: int
    zone_id: int


class IncidentUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    severity: Optional[IncidentSeverity] = None
    status: Optional[IncidentStatus] = None
    occurred_at: Optional[datetime] = None
    worker_id: Optional[int] = None
    zone_id: Optional[int] = None


class PermitCreate(BaseModel):
    permit_number: str
    permit_type: PermitType
    status: PermitStatus = PermitStatus.PENDING
    description: str
    issued_at: datetime
    expires_at: datetime
    worker_id: int
    zone_id: int


class PermitUpdate(BaseModel):
    permit_number: Optional[str] = None
    permit_type: Optional[PermitType] = None
    status: Optional[PermitStatus] = None
    description: Optional[str] = None
    issued_at: Optional[datetime] = None
    expires_at: Optional[datetime] = None
    worker_id: Optional[int] = None
    zone_id: Optional[int] = None
