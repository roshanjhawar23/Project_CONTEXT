from datetime import time

from sqlalchemy import String, Time
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.app.models.base import Base


class Shift(Base):
    __tablename__ = "shifts"

    shift_id: Mapped[int] = mapped_column(primary_key=True)

    shift_name: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False,
    )

    start_time: Mapped[time] = mapped_column(
        Time,
        nullable=False,
    )

    end_time: Mapped[time] = mapped_column(
        Time,
        nullable=False,
    )

    workers = relationship(
        "Worker",
        back_populates="shift",
    )