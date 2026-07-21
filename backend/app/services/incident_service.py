from typing import List, Optional

from sqlalchemy.orm import Session

from backend.app.models.incident import Incident
from backend.app.repositories.incident_repository import incident_repository
from backend.app.services.base_service import BaseService


class IncidentService(BaseService):

    def __init__(self):
        super().__init__(incident_repository)

    def get_incident(
        self,
        db: Session,
        incident_id: int,
    ) -> Optional[Incident]:
        return self.repository.get_by_id(db, incident_id)

    def get_worker_incidents(
        self,
        db: Session,
        worker_id: int,
    ) -> List[Incident]:
        return self.repository.get_by_worker(db, worker_id)

    def get_zone_incidents(
        self,
        db: Session,
        zone_id: int,
    ) -> List[Incident]:
        return self.repository.get_by_zone(db, zone_id)

    def get_open_incidents(
        self,
        db: Session,
    ) -> List[Incident]:
        return self.repository.get_open_incidents(db)

    def get_critical_incidents(
        self,
        db: Session,
    ) -> List[Incident]:
        return self.repository.get_critical_incidents(db)

    def get_status(
        self,
        db: Session,
        status,
    ) -> List[Incident]:
        return self.repository.get_by_status(db, status)


incident_service = IncidentService()