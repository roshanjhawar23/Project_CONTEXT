from typing import List, Optional

from sqlalchemy.orm import Session

from backend.app.models.alert import Alert
from backend.app.repositories.alert_repository import alert_repository
from backend.app.services.base_service import BaseService


class AlertService(BaseService):

    def __init__(self):
        super().__init__(alert_repository)

    def get_alert(
        self,
        db: Session,
        alert_id: int,
    ) -> Optional[Alert]:
        return self.repository.get_by_id(db, alert_id)

    def get_status(
        self,
        db: Session,
        status,
    ) -> List[Alert]:
        return self.repository.get_by_status(db, status)

    def get_type(
        self,
        db: Session,
        alert_type,
    ) -> List[Alert]:
        return self.repository.get_by_type(db, alert_type)

    def get_worker_alerts(
        self,
        db: Session,
        worker_id: int,
    ) -> List[Alert]:
        return self.repository.get_by_worker(db, worker_id)


alert_service = AlertService()