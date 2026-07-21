from typing import List, Optional

from sqlalchemy.orm import Session

from backend.app.models.maintenance import Maintenance
from backend.app.repositories.base_repository import BaseRepository


class MaintenanceRepository(BaseRepository[Maintenance]):

    def __init__(self):
        super().__init__(Maintenance)

    def get_by_id(self, db: Session, maintenance_id: int) -> Optional[Maintenance]:
        return self.get_by_field(db, "maintenance_id", maintenance_id)

    def get_by_machine(self, db: Session, machine_id: int) -> List[Maintenance]:
        return (
            db.query(Maintenance)
            .filter(Maintenance.machine_id == machine_id)
            .all()
        )

    def get_by_status(self, db: Session, status) -> List[Maintenance]:
        return (
            db.query(Maintenance)
            .filter(Maintenance.status == status)
            .all()
        )

    def get_by_priority(self, db: Session, priority) -> List[Maintenance]:
        return (
            db.query(Maintenance)
            .filter(Maintenance.priority == priority)
            .all()
        )

    def search_by_title(self, db: Session, keyword: str) -> List[Maintenance]:
        return (
            db.query(Maintenance)
            .filter(Maintenance.title.ilike(f"%{keyword}%"))
            .all()
        )


maintenance_repository = MaintenanceRepository()