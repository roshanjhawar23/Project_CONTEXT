from typing import List, Optional

from sqlalchemy.orm import Session

from backend.app.models.zone import Zone
from backend.app.repositories.zone_repository import zone_repository
from backend.app.services.base_service import BaseService


class ZoneService(BaseService):

    def __init__(self):
        super().__init__(zone_repository)

    def get_zone(
        self,
        db: Session,
        zone_id: int,
    ) -> Optional[Zone]:
        return self.repository.get_by_id(db, zone_id)

    def get_by_name(
        self,
        db: Session,
        zone_name: str,
    ) -> Optional[Zone]:
        return self.repository.get_by_name(db, zone_name)

    def get_building(
        self,
        db: Session,
        building: str,
    ) -> List[Zone]:
        return self.repository.get_by_building(db, building)

    def get_risk_level(
        self,
        db: Session,
        risk_level,
    ) -> List[Zone]:
        return self.repository.get_by_risk_level(db, risk_level)


zone_service = ZoneService()