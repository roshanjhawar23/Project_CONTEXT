from logging.config import fileConfig

from sqlalchemy import pool
from alembic import context

from backend.app.db.config import db_config
from backend.app.db.postgres import engine
from backend.app.models.base import Base

# Import all models so Alembic can detect them
from backend.app.models import (
    Alert,
    Incident,
    Machine,
    Maintenance,
    Permit,
    Sensor,
    Shift,
    Worker,
    Zone,
)

config = context.config

# Use your PostgreSQL URL
config.set_main_option(
    "sqlalchemy.url",
    db_config.postgres_url,
)

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

target_metadata = Base.metadata


def run_migrations_offline() -> None:
    context.configure(
        url=db_config.postgres_url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True,
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    with engine.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()