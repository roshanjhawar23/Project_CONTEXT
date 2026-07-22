from datetime import datetime

from sqlalchemy import DateTime, Enum, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.app.models.base import Base
from backend.app.models.enums import MachineStatus
from backend.app.models.mixins import TimestampMixin


class Machine(TimestampMixin, Base):
    __tablename__ = "machines"

    machine_id: Mapped[int] = mapped_column(primary_key=True)

    machine_code: Mapped[str] = mapped_column(String(30), unique=True, nullable=False)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    category: Mapped[str] = mapped_column(String(100), nullable=False)
    manufacturer: Mapped[str] = mapped_column(String(100), nullable=False)

    status: Mapped[MachineStatus] = mapped_column(
        Enum(
            MachineStatus,
            name="machine_status_enum",
        ),
        nullable=False,
    )

    zone_id: Mapped[int] = mapped_column(
        ForeignKey("zones.zone_id"),
        nullable=False,
    )

    last_service: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
                )

    next_service: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
    )

    zone: Mapped["Zone"] = relationship(
        back_populates="machines",
    )

    sensors: Mapped[list["Sensor"]] = relationship(
        back_populates="machine",
    )

    maintenance_tasks: Mapped[list["Maintenance"]] = relationship(
        back_populates="machine",
    )                                           