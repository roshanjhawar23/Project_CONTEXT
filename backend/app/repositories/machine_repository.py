from typing import List, Optional

from sqlalchemy.orm import Session

from backend.app.models.machine import Machine
from backend.app.repositories.base_repository import BaseRepository


class MachineRepository(BaseRepository[Machine]):
    """
    Repository for Machine database operations.
    """

    def __init__(self):
        super().__init__(Machine)

    # ---------------------------------------------------------
    # Primary Key
    # ---------------------------------------------------------

    def get_by_id(
        self,
        db: Session,
        machine_id: int,
    ) -> Optional[Machine]:
        return self.get_by_field(
            db,
            "machine_id",
            machine_id,
        )

    # ---------------------------------------------------------
    # Machine Code
    # ---------------------------------------------------------

    def get_by_machine_code(
        self,
        db: Session,
        machine_code: str,
    ) -> Optional[Machine]:
        return self.get_by_field(
            db,
            "machine_code",
            machine_code,
        )

    # ---------------------------------------------------------
    # Category
    # ---------------------------------------------------------

    def get_by_category(
        self,
        db: Session,
        category: str,
    ) -> List[Machine]:
        return (
            db.query(Machine)
            .filter(Machine.category == category)
            .all()
        )

    # ---------------------------------------------------------
    # Manufacturer
    # ---------------------------------------------------------

    def get_by_manufacturer(
        self,
        db: Session,
        manufacturer: str,
    ) -> List[Machine]:
        return (
            db.query(Machine)
            .filter(Machine.manufacturer == manufacturer)
            .all()
        )

    # ---------------------------------------------------------
    # Status
    # ---------------------------------------------------------

    def get_by_status(
        self,
        db: Session,
        status,
    ) -> List[Machine]:
        return (
            db.query(Machine)
            .filter(Machine.status == status)
            .all()
        )

    # ---------------------------------------------------------
    # Search
    # ---------------------------------------------------------

    def search_by_name(
        self,
        db: Session,
        keyword: str,
    ) -> List[Machine]:
        return (
            db.query(Machine)
            .filter(
                Machine.name.ilike(f"%{keyword}%")
            )
            .all()
        )

    # ---------------------------------------------------------
    # Existence Check
    # ---------------------------------------------------------

    def machine_code_exists(
        self,
        db: Session,
        machine_code: str,
    ) -> bool:
        return self.exists(
            db,
            "machine_code",
            machine_code,
        )


# Singleton instance
machine_repository = MachineRepository()