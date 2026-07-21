from typing import List, Optional

from sqlalchemy.orm import Session

from backend.app.models.machine import Machine
from backend.app.repositories.machine_repository import machine_repository
from backend.app.services.base_service import BaseService


class MachineService(BaseService):

    def __init__(self):
        super().__init__(machine_repository)

    def get_machine(
        self,
        db: Session,
        machine_id: int,
    ) -> Optional[Machine]:
        return self.repository.get_by_id(db, machine_id)

    def get_machine_by_code(
        self,
        db: Session,
        machine_code: str,
    ) -> Optional[Machine]:
        return self.repository.get_by_machine_code(
            db,
            machine_code,
        )

    def get_by_category(
        self,
        db: Session,
        category: str,
    ) -> List[Machine]:
        return self.repository.get_by_category(
            db,
            category,
        )

    def get_by_status(
        self,
        db: Session,
        status,
    ) -> List[Machine]:
        return self.repository.get_by_status(
            db,
            status,
        )

    def search(
        self,
        db: Session,
        keyword: str,
    ) -> List[Machine]:
        return self.repository.search_by_name(
            db,
            keyword,
        )


machine_service = MachineService()