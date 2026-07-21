from sqlalchemy import Enum, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.app.models.base import Base
from backend.app.models.enums import WorkerStatus
from backend.app.models.mixins import TimestampMixin


class Worker(TimestampMixin, Base):
    __tablename__ = "workers"

    worker_id: Mapped[int] = mapped_column(primary_key=True)

    employee_code: Mapped[str] = mapped_column(
        String(20),
        unique=True,
        nullable=False,
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    department: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    designation: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    phone: Mapped[str] = mapped_column(
        String(15),
        nullable=False,
    )

    email: Mapped[str] = mapped_column(
        String(120),
        unique=True,
        nullable=False,
    )

    status: Mapped[WorkerStatus] = mapped_column(
        Enum(
            WorkerStatus,
            name="worker_status_enum",
        ),
        nullable=False,
    )

    shift_id: Mapped[int] = mapped_column(
        ForeignKey("shifts.shift_id"),
        nullable=False,
    )

    zone_id: Mapped[int] = mapped_column(
        ForeignKey("zones.zone_id"),
        nullable=False,
    )

    shift: Mapped["Shift"] = relationship(
        back_populates="workers",
    )

    zone: Mapped["Zone"] = relationship(
        back_populates="workers",
    )

    permits: Mapped[list["Permit"]] = relationship(
        back_populates="worker",
    )