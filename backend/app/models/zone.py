from sqlalchemy import Enum, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.app.models.base import Base
from backend.app.models.enums import RiskLevel
from backend.app.models.mixins import TimestampMixin


class Zone(TimestampMixin, Base):
    __tablename__ = "zones"

    zone_id: Mapped[int] = mapped_column(primary_key=True)

    zone_name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False,
    )

    building: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    floor: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    risk_level: Mapped[RiskLevel] = mapped_column(
        Enum(
            RiskLevel,
            name="risk_level_enum",
        ),
        nullable=False,
    )

    workers = relationship(
        "Worker",
        back_populates="zone",
    )

    machines = relationship(
        "Machine",
        back_populates="zone",
    )

    permits = relationship(
        "Permit",
        back_populates="zone",
    )

    incidents = relationship(
        "Incident",
        back_populates="zone",
    )