from typing import List, Optional

from sqlalchemy.orm import Session

from backend.app.models.permit import Permit
from backend.app.repositories.permit_repository import permit_repository
from backend.app.services.base_service import BaseService


class PermitService(BaseService):

    def __init__(self):
        super().__init__(permit_repository)

    def get_permit(
        self,
        db: Session,
        permit_id: int,
    ) -> Optional[Permit]:
        return self.repository.get_by_id(db, permit_id)

    def get_permit_number(
        self,
        db: Session,
        permit_number: str,
    ) -> Optional[Permit]:
        return self.repository.get_by_permit_number(db, permit_number)

    def get_worker_permits(
        self,
        db: Session,
        worker_id: int,
    ) -> List[Permit]:
        return self.repository.get_by_worker(db, worker_id)

    def get_zone_permits(
        self,
        db: Session,
        zone_id: int,
    ) -> List[Permit]:
        return self.repository.get_by_zone(db, zone_id)

    def get_active_permits(
        self,
        db: Session,
    ) -> List[Permit]:
        return self.repository.get_active_permits(db)

    def get_status(
        self,
        db: Session,
        status,
    ) -> List[Permit]:
        return self.repository.get_by_status(db, status)


permit_service = PermitService()