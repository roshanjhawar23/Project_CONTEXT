from typing import List, Optional

from sqlalchemy.orm import Session

from backend.app.models.alert import Alert
from backend.app.repositories.base_repository import BaseRepository


class AlertRepository(BaseRepository[Alert]):

    def __init__(self):
        super().__init__(Alert)

    def get_by_id(self, db: Session, alert_id: int) -> Optional[Alert]:
        return self.get_by_field(db, "alert_id", alert_id)

    def get_by_status(self, db: Session, status) -> List[Alert]:
        return (
            db.query(Alert)
            .filter(Alert.status == status)
            .all()
        )

    def get_by_type(self, db: Session, alert_type) -> List[Alert]:
        return (
            db.query(Alert)
            .filter(Alert.alert_type == alert_type)
            .all()
        )

    def get_by_worker(self, db: Session, worker_id: int) -> List[Alert]:
        return (
            db.query(Alert)
            .filter(Alert.created_by_worker_id == worker_id)
            .all()
        )

    def search_by_title(self, db: Session, keyword: str) -> List[Alert]:
        return (
            db.query(Alert)
            .filter(Alert.title.ilike(f"%{keyword}%"))
            .all()
        )


alert_repository = AlertRepository()