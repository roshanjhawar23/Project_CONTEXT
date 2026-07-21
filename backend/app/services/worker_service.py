from typing import List, Optional

from sqlalchemy.orm import Session

from backend.app.models.worker import Worker
from backend.app.repositories.worker_repository import worker_repository
from backend.app.services.base_service import BaseService


class WorkerService(BaseService):

    def __init__(self):
        super().__init__(worker_repository)

    def get_worker(
        self,
        db: Session,
        worker_id: int,
    ) -> Optional[Worker]:
        return self.repository.get_by_id(db, worker_id)

    def get_by_employee_code(
        self,
        db: Session,
        employee_code: str,
    ) -> Optional[Worker]:
        return self.repository.get_by_employee_code(
            db,
            employee_code,
        )

    def get_department(
        self,
        db: Session,
        department: str,
    ) -> List[Worker]:
        return self.repository.get_by_department(
            db,
            department,
        )

    def get_shift(
        self,
        db: Session,
        shift_id: int,
    ) -> List[Worker]:
        return self.repository.get_by_shift(
            db,
            shift_id,
        )

    def get_zone(
        self,
        db: Session,
        zone_id: int,
    ) -> List[Worker]:
        return self.repository.get_by_zone(
            db,
            zone_id,
        )

    def search(
        self,
        db: Session,
        keyword: str,
    ) -> List[Worker]:
        return self.repository.search_by_name(
            db,
            keyword,
        )


worker_service = WorkerService()