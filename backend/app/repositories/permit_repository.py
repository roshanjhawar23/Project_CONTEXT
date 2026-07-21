from typing import List, Optional

from sqlalchemy.orm import Session

from backend.app.models.permit import Permit
from backend.app.repositories.base_repository import BaseRepository


class PermitRepository(BaseRepository[Permit]):
    """
    Repository for Permit database operations.
    """

    def __init__(self):
        super().__init__(Permit)

    # ---------------------------------------------------------
    # Primary Key
    # ---------------------------------------------------------

    def get_by_id(
        self,
        db: Session,
        permit_id: int,
    ) -> Optional[Permit]:
        return self.get_by_field(
            db,
            "permit_id",
            permit_id,
        )

    # ---------------------------------------------------------
    # Permit Number
    # ---------------------------------------------------------

    def get_by_permit_number(
        self,
        db: Session,
        permit_number: str,
    ) -> Optional[Permit]:
        return self.get_by_field(
            db,
            "permit_number",
            permit_number,
        )

    # ---------------------------------------------------------
    # Worker
    # ---------------------------------------------------------

    def get_by_worker(
        self,
        db: Session,
        worker_id: int,
    ) -> List[Permit]:
        return (
            db.query(Permit)
            .filter(Permit.worker_id == worker_id)
            .all()
        )

    # ---------------------------------------------------------
    # Zone
    # ---------------------------------------------------------

    def get_by_zone(
        self,
        db: Session,
        zone_id: int,
    ) -> List[Permit]:
        return (
            db.query(Permit)
            .filter(Permit.zone_id == zone_id)
            .all()
        )

    # ---------------------------------------------------------
    # Permit Type
    # ---------------------------------------------------------

    def get_by_permit_type(
        self,
        db: Session,
        permit_type,
    ) -> List[Permit]:
        return (
            db.query(Permit)
            .filter(Permit.permit_type == permit_type)
            .all()
        )

    # ---------------------------------------------------------
    # Status
    # ---------------------------------------------------------

    def get_by_status(
        self,
        db: Session,
        status,
    ) -> List[Permit]:
        return (
            db.query(Permit)
            .filter(Permit.status == status)
            .all()
        )

    # ---------------------------------------------------------
    # Active Permits
    # ---------------------------------------------------------

    def get_active_permits(
        self,
        db: Session,
    ) -> List[Permit]:
        return (
            db.query(Permit)
            .filter(Permit.status == "APPROVED")
            .all()
        )

    # ---------------------------------------------------------
    # Expiring Permits
    # ---------------------------------------------------------

    def get_expiring_permits(
        self,
        db: Session,
        current_time,
    ) -> List[Permit]:
        return (
            db.query(Permit)
            .filter(Permit.expires_at <= current_time)
            .all()
        )

    # ---------------------------------------------------------
    # Search
    # ---------------------------------------------------------

    def search_by_description(
        self,
        db: Session,
        keyword: str,
    ) -> List[Permit]:
        return (
            db.query(Permit)
            .filter(
                Permit.description.ilike(f"%{keyword}%")
            )
            .all()
        )


permit_repository = PermitRepository()