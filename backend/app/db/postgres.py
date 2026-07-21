from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from backend.app.db.config import db_config


def get_engine():
    return create_engine(
        db_config.postgres_url,
        pool_pre_ping=True,
    )


engine = get_engine()


SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)