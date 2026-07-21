from typing import List, Optional

from sqlalchemy.orm import Session

from backend.app.models.zone import Zone
from backend.app.repositories.base_repository import BaseRepository


class ZoneRepository(BaseRepository[Zone]):

    def __init__(self):
        super().__init__(Zone)

    def get_by_id(self, db: Session, zone_id: int) -> Optional[Zone]:
        return self.get_by_field(db, "zone_id", zone_id)

    def get_by_name(self, db: Session, zone_name: str) -> Optional[Zone]:
        return self.get_by_field(db, "zone_name", zone_name)

    def get_by_building(self, db: Session, building: str) -> List[Zone]:
        return (
            db.query(Zone)
            .filter(Zone.building == building)
            .all()
        )

    def get_by_risk_level(self, db: Session, risk_level) -> List[Zone]:
        return (
            db.query(Zone)
            .filter(Zone.risk_level == risk_level)
            .all()
        )

    def search_by_name(self, db: Session, keyword: str) -> List[Zone]:
        return (
            db.query(Zone)
            .filter(Zone.zone_name.ilike(f"%{keyword}%"))
            .all()
        )


zone_repository = ZoneRepository()