from typing import List, Optional

from sqlalchemy.orm import Session

from backend.app.models.worker import Worker
from backend.app.repositories.base_repository import BaseRepository


class WorkerRepository(BaseRepository[Worker]):
    """
    Repository for Worker database operations.
    """

    def __init__(self):
        super().__init__(Worker)

    # ---------------------------------------------------------
    # Primary Key
    # ---------------------------------------------------------

    def get_by_id(
        self,
        db: Session,
        worker_id: int,
    ) -> Optional[Worker]:
        return self.get_by_field(
            db,
            "worker_id",
            worker_id,
        )

    # ---------------------------------------------------------
    # Employee Code
    # ---------------------------------------------------------

    def get_by_employee_code(
        self,
        db: Session,
        employee_code: str,
    ) -> Optional[Worker]:
        return self.get_by_field(
            db,
            "employee_code",
            employee_code,
        )

    # ---------------------------------------------------------
    # Email
    # ---------------------------------------------------------

    def get_by_email(
        self,
        db: Session,
        email: str,
    ) -> Optional[Worker]:
        return self.get_by_field(
            db,
            "email",
            email,
        )

    # ---------------------------------------------------------
    # Department
    # ---------------------------------------------------------

    def get_by_department(
        self,
        db: Session,
        department: str,
    ) -> List[Worker]:
        return (
            db.query(Worker)
            .filter(Worker.department == department)
            .all()
        )

    # ---------------------------------------------------------
    # Designation
    # ---------------------------------------------------------

    def get_by_designation(
        self,
        db: Session,
        designation: str,
    ) -> List[Worker]:
        return (
            db.query(Worker)
            .filter(Worker.designation == designation)
            .all()
        )

    # ---------------------------------------------------------
    # Shift
    # ---------------------------------------------------------

    def get_by_shift(
        self,
        db: Session,
        shift_id: int,
    ) -> List[Worker]:
        return (
            db.query(Worker)
            .filter(Worker.shift_id == shift_id)
            .all()
        )

    # ---------------------------------------------------------
    # Zone
    # ---------------------------------------------------------

    def get_by_zone(
        self,
        db: Session,
        zone_id: int,
    ) -> List[Worker]:
        return (
            db.query(Worker)
            .filter(Worker.zone_id == zone_id)
            .all()
        )

    # ---------------------------------------------------------
    # Status
    # ---------------------------------------------------------

    def get_by_status(
        self,
        db: Session,
        status,
    ) -> List[Worker]:
        return (
            db.query(Worker)
            .filter(Worker.status == status)
            .all()
        )

    # ---------------------------------------------------------
    # Search
    # ---------------------------------------------------------

    def search_by_name(
        self,
        db: Session,
        keyword: str,
    ) -> List[Worker]:
        return (
            db.query(Worker)
            .filter(
                Worker.name.ilike(f"%{keyword}%")
            )
            .all()
        )

    # ---------------------------------------------------------
    # Exists
    # ---------------------------------------------------------

    def employee_exists(
        self,
        db: Session,
        employee_code: str,
    ) -> bool:
        return self.exists(
            db,
            "employee_code",
            employee_code,
        )


worker_repository = WorkerRepository()