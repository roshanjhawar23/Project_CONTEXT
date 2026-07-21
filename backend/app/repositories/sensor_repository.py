from typing import List, Optional

from sqlalchemy.orm import Session

from backend.app.models.sensor import Sensor
from backend.app.repositories.base_repository import BaseRepository


class SensorRepository(BaseRepository[Sensor]):
    """
    Repository for Sensor database operations.
    """

    def __init__(self):
        super().__init__(Sensor)

    # ---------------------------------------------------------
    # Primary Key
    # ---------------------------------------------------------

    def get_by_id(
        self,
        db: Session,
        sensor_id: int,
    ) -> Optional[Sensor]:
        return self.get_by_field(
            db,
            "sensor_id",
            sensor_id,
        )

    # ---------------------------------------------------------
    # Machine
    # ---------------------------------------------------------

    def get_by_machine(
        self,
        db: Session,
        machine_id: int,
    ) -> List[Sensor]:
        return (
            db.query(Sensor)
            .filter(Sensor.machine_id == machine_id)
            .all()
        )

    # ---------------------------------------------------------
    # Sensor Type
    # ---------------------------------------------------------

    def get_by_sensor_type(
        self,
        db: Session,
        sensor_type: str,
    ) -> List[Sensor]:
        return (
            db.query(Sensor)
            .filter(Sensor.sensor_type == sensor_type)
            .all()
        )

    # ---------------------------------------------------------
    # Status
    # ---------------------------------------------------------

    def get_by_status(
        self,
        db: Session,
        status,
    ) -> List[Sensor]:
        return (
            db.query(Sensor)
            .filter(Sensor.status == status)
            .all()
        )

    # ---------------------------------------------------------
    # Faulty Sensors
    # ---------------------------------------------------------

    def get_faulty_sensors(
        self,
        db: Session,
    ) -> List[Sensor]:
        return (
            db.query(Sensor)
            .filter(Sensor.status == "FAULT")
            .all()
        )

    # ---------------------------------------------------------
    # Active Sensors
    # ---------------------------------------------------------

    def get_active_sensors(
        self,
        db: Session,
    ) -> List[Sensor]:
        return (
            db.query(Sensor)
            .filter(Sensor.status == "ACTIVE")
            .all()
        )

    # ---------------------------------------------------------
    # Search
    # ---------------------------------------------------------

    def search_sensor_type(
        self,
        db: Session,
        keyword: str,
    ) -> List[Sensor]:
        return (
            db.query(Sensor)
            .filter(
                Sensor.sensor_type.ilike(f"%{keyword}%")
            )
            .all()
        )


sensor_repository = SensorRepository()