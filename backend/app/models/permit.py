from datetime import datetime

from sqlalchemy import DateTime, Enum, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.app.models.base import Base
from backend.app.models.enums import PermitStatus, PermitType
from backend.app.models.mixins import TimestampMixin


class Permit(TimestampMixin, Base):
    __tablename__ = "permits"

    permit_id: Mapped[int] = mapped_column(primary_key=True)

    permit_number: Mapped[str] = mapped_column(
        String(30),
        unique=True,
        nullable=False,
    )

    permit_type: Mapped[PermitType] = mapped_column(
        Enum(
            PermitType,
            name="permit_type_enum",
        ),
        nullable=False,
    )

    status: Mapped[PermitStatus] = mapped_column(
        Enum(
            PermitStatus,
            name="permit_status_enum",
        ),
        nullable=False,
    )

    description: Mapped[str] = mapped_column(
        String(500),
        nullable=False,
    )

    issued_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
    )

    expires_at: Mapped[datetime] = mapped_column(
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

    worker: Mapped["Worker"] = relationship(
        back_populates="permits",
    )

    zone: Mapped["Zone"] = relationship(
        back_populates="permits",
    )