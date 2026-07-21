from typing import Generic, TypeVar, Type, List, Optional

from sqlalchemy.orm import Session

ModelType = TypeVar("ModelType")


class BaseRepository(Generic[ModelType]):
    """
    Generic repository implementing reusable CRUD operations.
    """

    def __init__(self, model: Type[ModelType]):
        self.model = model

    def get_by_field(
        self,
        db: Session,
        field_name: str,
        value,
    ) -> Optional[ModelType]:
        """
        Fetch a single record by any field.
        Example:
            get_by_field(db, "worker_id", 1)
        """
        return (
            db.query(self.model)
            .filter(getattr(self.model, field_name) == value)
            .first()
        )

    def get_all(
        self,
        db: Session,
    ) -> List[ModelType]:
        """
        Fetch all records.
        """
        return db.query(self.model).all()

    def create(
        self,
        db: Session,
        obj: ModelType,
    ) -> ModelType:
        """
        Insert a new record.
        """
        db.add(obj)
        db.commit()
        db.refresh(obj)
        return obj

    def update(
        self,
        db: Session,
        obj: ModelType,
    ) -> ModelType:
        """
        Update an existing record.
        """
        db.add(obj)
        db.commit()
        db.refresh(obj)
        return obj

    def delete(
        self,
        db: Session,
        obj: ModelType,
    ) -> None:
        """
        Delete a record.
        """
        db.delete(obj)
        db.commit()

    def exists(
        self,
        db: Session,
        field_name: str,
        value,
    ) -> bool:
        """
        Check if a record exists.
        """
        return (
            db.query(self.model)
            .filter(getattr(self.model, field_name) == value)
            .first()
            is not None
        )

    def count(
        self,
        db: Session,
    ) -> int:
        """
        Count total records.
        """
        return db.query(self.model).count()

    def get_paginated(
        self,
        db: Session,
        skip: int = 0,
        limit: int = 100,
    ) -> List[ModelType]:
        """
        Pagination support.
        """
        return (
            db.query(self.model)
            .offset(skip)
            .limit(limit)
            .all()
        )