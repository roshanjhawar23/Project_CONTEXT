from typing import Generic, TypeVar, List, Optional, Any

from sqlalchemy.orm import Session

RepositoryType = TypeVar("RepositoryType")
ModelType = TypeVar("ModelType")


class BaseService(Generic[RepositoryType, ModelType]):
    """
    Base Service Layer

    Acts as an abstraction over repositories.
    Business logic should live here instead of repositories.
    """

    def __init__(self, repository: RepositoryType):
        self.repository = repository

    def create(
        self,
        db: Session,
        obj: ModelType,
    ) -> ModelType:
        return self.repository.create(db, obj)

    def update(
        self,
        db: Session,
        obj: ModelType,
    ) -> ModelType:
        return self.repository.update(db, obj)

    def delete(
        self,
        db: Session,
        obj: ModelType,
    ) -> None:
        self.repository.delete(db, obj)

    def get_all(
        self,
        db: Session,
    ) -> List[ModelType]:
        return self.repository.get_all(db)

    def get_paginated(
        self,
        db: Session,
        skip: int = 0,
        limit: int = 100,
    ) -> List[ModelType]:
        return self.repository.get_paginated(
            db,
            skip,
            limit,
        )

    def count(
        self,
        db: Session,
    ) -> int:
        return self.repository.count(db)

    def exists(
        self,
        db: Session,
        field_name: str,
        value: Any,
    ) -> bool:
        return self.repository.exists(
            db,
            field_name,
            value,
        )