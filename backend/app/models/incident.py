from datetime import datetime

from sqlalchemy import DateTime, Enum, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.app.models.base import Base
from backend.app.models.enums import IncidentSeverity, IncidentStatus
from backend.app.models.mixins import TimestampMixin


class Incident(TimestampMixin, Base):
    __tablename__ = "incidents"

    incident_id: Mapped[int] = mapped_column(primary_key=True)

    title: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
    )

    description: Mapped[str] = mapped_column(
        String(1000),
        nullable=False,
    )

    severity: Mapped[IncidentSeverity] = mapped_column(
        Enum(
            IncidentSeverity,
            name="incident_severity_enum",
        ),
        nullable=False,
    )

    status: Mapped[IncidentStatus] = mapped_column(
        Enum(
            IncidentStatus,
            name="incident_status_enum",
        ),
        nullable=False,
    )

    occurred_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
    )

    worker_id: Mapped[int] = mapped_column(
        ForeignKey("workers.worker_id"),
        nullable=False,
    )

    zone_id: Mapped[int] = mapped_column(
        ForeignKey("zones.zone_id"),
        nullable=False,
    )

    worker: Mapped["Worker"] = relationship()

    zone: Mapped["Zone"] = relationship(
        back_populates="incidents",
    )