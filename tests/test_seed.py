"""The demo seed loads a consistent scenario and is idempotent."""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from backend.app.models.base import Base
from backend.app.seed import seed_demo_data
from backend.app.services.context_service import ContextService


def _session():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)
    return sessionmaker(bind=engine)()


def test_seed_populates_every_table():
    counts = seed_demo_data(_session())
    assert counts["zones"] == 4
    assert counts["machines"] == 8
    assert counts["workers"] == 10
    assert counts["incidents"] == 3
    assert all(value > 0 for value in counts.values())


def test_seed_is_idempotent():
    db = _session()
    assert seed_demo_data(db)
    assert seed_demo_data(db) == {}


def test_dashboard_context_reflects_seeded_data():
    db = _session()
    seed_demo_data(db)
    context = ContextService().build_dashboard_context(db)
    assert context["machines"] == 8
    assert context["incidents"] == 3
