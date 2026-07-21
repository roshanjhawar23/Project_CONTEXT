from typing import List, Optional

from sqlalchemy.orm import Session

from backend.app.models.sensor import Sensor
from backend.app.repositories.sensor_repository import sensor_repository
from backend.app.services.base_service import BaseService


class SensorService(BaseService):

    def __init__(self):
        super().__init__(sensor_repository)

    def get_sensor(
        self,
        db: Session,
        sensor_id: int,
    ) -> Optional[Sensor]:
        return self.repository.get_by_id(
            db,
            sensor_id,
        )

    def get_machine_sensors(
        self,
        db: Session,
        machine_id: int,
    ) -> List[Sensor]:
        return self.repository.get_by_machine(
            db,
            machine_id,
        )

    def get_faulty(
        self,
        db: Session,
    ) -> List[Sensor]:
        return self.repository.get_faulty_sensors(db)

    def get_active(
        self,
        db: Session,
    ) -> List[Sensor]:
        return self.repository.get_active_sensors(db)

    def get_status(
        self,
        db: Session,
        status,
    ) -> List[Sensor]:
        return self.repository.get_by_status(
            db,
            status,
        )

    def search(
        self,
        db: Session,
        keyword: str,
    ) -> List[Sensor]:
        return self.repository.search_sensor_type(
            db,
            keyword,
        )


sensor_service = SensorService()