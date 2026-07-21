from typing import Optional

from sqlalchemy.orm import Session

from backend.app.models.shift import Shift
from backend.app.repositories.shift_repository import shift_repository
from backend.app.services.base_service import BaseService


class ShiftService(BaseService):

    def __init__(self):
        super().__init__(shift_repository)

    def get_shift(
        self,
        db: Session,
        shift_id: int,
    ) -> Optional[Shift]:
        return self.repository.get_by_id(db, shift_id)

    def get_by_name(
        self,
        db: Session,
        shift_name: str,
    ) -> Optional[Shift]:
        return self.repository.get_by_name(db, shift_name)


shift_service = ShiftService()