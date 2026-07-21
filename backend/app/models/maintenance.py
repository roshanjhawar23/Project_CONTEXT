from datetime import datetime

from sqlalchemy import DateTime, Enum, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.app.models.base import Base
from backend.app.models.enums import MaintenancePriority, MaintenanceStatus
from backend.app.models.mixins import TimestampMixin


class Maintenance(TimestampMixin, Base):
    __tablename__ = "maintenance_tasks"

    maintenance_id: Mapped[int] = mapped_column(primary_key=True)

    title: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
    )

    description: Mapped[str] = mapped_column(
        String(1000),
        nullable=False,
    )

    priority: Mapped[MaintenancePriority] = mapped_column(
        Enum(
            MaintenancePriority,
            name="maintenance_priority_enum",
        ),
        nullable=False,
    )

    status: Mapped[MaintenanceStatus] = mapped_column(
        Enum(
            MaintenanceStatus,
            name="maintenance_status_enum",
        ),
        nullable=False,
    )

    scheduled_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
    )

    machine_id: Mapped[int] = mapped_column(
        ForeignKey("machines.machine_id"),
        nullable=False,
    )

    machine: Mapped["Machine"] = relationship(
        back_populates="maintenance_tasks",
    )