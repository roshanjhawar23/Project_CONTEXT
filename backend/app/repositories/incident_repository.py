from typing import List, Optional

from sqlalchemy.orm import Session

from backend.app.models.incident import Incident
from backend.app.repositories.base_repository import BaseRepository


class IncidentRepository(BaseRepository[Incident]):
    """
    Repository for Incident database operations.
    """

    def __init__(self):
        super().__init__(Incident)

    # ---------------------------------------------------------
    # Primary Key
    # ---------------------------------------------------------

    def get_by_id(
        self,
        db: Session,
        incident_id: int,
    ) -> Optional[Incident]:
        return self.get_by_field(
            db,
            "incident_id",
            incident_id,
        )

    # ---------------------------------------------------------
    # Worker
    # ---------------------------------------------------------

    def get_by_worker(
        self,
        db: Session,
        worker_id: int,
    ) -> List[Incident]:
        return (
            db.query(Incident)
            .filter(Incident.worker_id == worker_id)
            .all()
        )

    # ---------------------------------------------------------
    # Zone
    # ---------------------------------------------------------

    def get_by_zone(
        self,
        db: Session,
        zone_id: int,
    ) -> List[Incident]:
        return (
            db.query(Incident)
            .filter(Incident.zone_id == zone_id)
            .all()
        )

    # ---------------------------------------------------------
    # Severity
    # ---------------------------------------------------------

    def get_by_severity(
        self,
        db: Session,
        severity,
    ) -> List[Incident]:
        return (
            db.query(Incident)
            .filter(Incident.severity == severity)
            .all()
        )

    # ---------------------------------------------------------
    # Status
    # ---------------------------------------------------------

    def get_by_status(
        self,
        db: Session,
        status,
    ) -> List[Incident]:
        return (
            db.query(Incident)
            .filter(Incident.status == status)
            .all()
        )

    # ---------------------------------------------------------
    # Critical Incidents
    # ---------------------------------------------------------

    def get_critical_incidents(
        self,
        db: Session,
    ) -> List[Incident]:
        return (
            db.query(Incident)
            .filter(Incident.severity == "CRITICAL")
            .all()
        )

    # ---------------------------------------------------------
    # Open Incidents
    # ---------------------------------------------------------

    def get_open_incidents(
        self,
        db: Session,
    ) -> List[Incident]:
        return (
            db.query(Incident)
            .filter(Incident.status == "OPEN")
            .all()
        )

    # ---------------------------------------------------------
    # Search
    # ---------------------------------------------------------

    def search_by_title(
        self,
        db: Session,
        keyword: str,
    ) -> List[Incident]:
        return (
            db.query(Incident)
            .filter(
                Incident.title.ilike(f"%{keyword}%")
            )
            .all()
        )


incident_repository = IncidentRepository()