from sqlalchemy import Enum, Float, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.app.models.base import Base
from backend.app.models.enums import SensorStatus
from backend.app.models.mixins import TimestampMixin


class Sensor(TimestampMixin, Base):
    __tablename__ = "sensors"

    sensor_id: Mapped[int] = mapped_column(
        primary_key=True,
    )

    sensor_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )

    machine_id: Mapped[int] = mapped_column(
        ForeignKey("machines.machine_id"),
        nullable=False,
    )

    status: Mapped[SensorStatus] = mapped_column(
        Enum(
            SensorStatus,
            name="sensor_status_enum",
        ),
        nullable=False,
    )

    last_reading: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    unit: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    machine: Mapped["Machine"] = relationship(
        back_populates="sensors",
        lazy="selectin",
    )