from typing import List, Optional

from sqlalchemy.orm import Session

from backend.app.models.maintenance import Maintenance
from backend.app.repositories.maintenance_repository import maintenance_repository
from backend.app.services.base_service import BaseService


class MaintenanceService(BaseService):

    def __init__(self):
        super().__init__(maintenance_repository)

    def get_task(
        self,
        db: Session,
        maintenance_id: int,
    ) -> Optional[Maintenance]:
        return self.repository.get_by_id(db, maintenance_id)

    def get_machine_tasks(
        self,
        db: Session,
        machine_id: int,
    ) -> List[Maintenance]:
        return self.repository.get_by_machine(db, machine_id)

    def get_priority(
        self,
        db: Session,
        priority,
    ) -> List[Maintenance]:
        return self.repository.get_by_priority(db, priority)

    def get_status(
        self,
        db: Session,
        status,
    ) -> List[Maintenance]:
        return self.repository.get_by_status(db, status)


maintenance_service = MaintenanceService()