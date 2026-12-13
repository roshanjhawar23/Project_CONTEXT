"""Convert ORM objects (and nested containers) into JSON-safe values."""
from __future__ import annotations

from datetime import date, datetime, time
from enum import Enum
from typing import Any

from sqlalchemy import inspect
from sqlalchemy.orm import DeclarativeBase


def to_jsonable(value: Any) -> Any:
    if isinstance(value, Enum):
        return value.value
    if isinstance(value, (datetime, date, time)):
        return value.isoformat()
    if isinstance(value, dict):
        return {key: to_jsonable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple, set)):
        return [to_jsonable(item) for item in value]
    if isinstance(value, DeclarativeBase):
        mapper = inspect(value).mapper
        return {
            attr.key: to_jsonable(getattr(value, attr.key))
            for attr in mapper.column_attrs
        }
    return value
