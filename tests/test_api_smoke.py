"""Smoke tests: the API boots and the health endpoints respond.

These run without a live PostgreSQL or Neo4j instance (the TestClient is used
without the lifespan context, so no database connection is opened).
"""
from fastapi.testclient import TestClient

from backend.app.main import app

client = TestClient(app)


def test_root_reports_running():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_reasoning_health():
    response = client.get("/api/v1/reasoning/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_decision_health():
    response = client.get("/api/v1/decision/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
