from typing import Optional

from sqlalchemy.orm import Session

from backend.app.models.shift import Shift
from backend.app.repositories.base_repository import BaseRepository


class ShiftRepository(BaseRepository[Shift]):

    def __init__(self):
        super().__init__(Shift)

    def get_by_id(self, db: Session, shift_id: int) -> Optional[Shift]:
        return self.get_by_field(db, "shift_id", shift_id)

    def get_by_name(self, db: Session, shift_name: str) -> Optional[Shift]:
        return self.get_by_field(db, "shift_name", shift_name)


shift_repository = ShiftRepository()