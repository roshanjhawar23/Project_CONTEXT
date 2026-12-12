"""ContextService.build_dashboard_context aggregates entity counts."""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from backend.app.models.base import Base
from backend.app.services.context_service import ContextService


def test_dashboard_context_has_all_counts_on_empty_database():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)
    session = sessionmaker(bind=engine)()

    context = ContextService().build_dashboard_context(session)

    expected = {
        "machines", "workers", "alerts", "incidents", "permits",
        "sensors", "maintenance_tasks", "zones", "shifts",
    }
    assert expected <= set(context)
    assert all(context[key] == 0 for key in expected)
