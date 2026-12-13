"""End-to-end API behaviour against the seeded demo scenario (SQLite, no services needed)."""
import pytest

READ_ENDPOINTS = [
    "/api/v1/dashboard/",
    "/api/v1/machines/",
    "/api/v1/machines/1",
    "/api/v1/zones/",
    "/api/v1/zones/1",
    "/api/v1/incidents/",
    "/api/v1/incidents/1",
    "/api/v1/incidents/1/investigation",
    "/api/v1/incidents/machine/1",
    "/api/v1/incidents/severity/HIGH",
    "/api/v1/permits/",
    "/api/v1/permits/1",
    "/api/v1/permits/health",
    "/api/v1/permits/status/APPROVED",
    "/api/v1/permits/worker/1",
    "/api/v1/context/dashboard",
    "/api/v1/context/machine/1",
    "/api/v1/context/worker/1",
    "/api/v1/context/zone/1",
    "/api/v1/reasoning/zone/1",
    "/api/v1/attention/machine/1",
    "/api/v1/decision/worker/1",
]


@pytest.mark.parametrize("path", READ_ENDPOINTS)
def test_read_endpoint_returns_200(client, path):
    assert client.get(path).status_code == 200


def test_unknown_ids_return_404(client):
    for path in ["/api/v1/incidents/999", "/api/v1/permits/999", "/api/v1/machines/999", "/api/v1/zones/999"]:
        assert client.get(path).status_code == 404


def test_dashboard_is_computed_from_data(client):
    data = client.get("/api/v1/dashboard/").json()
    assert (data["machines"], data["workers"], data["incidents"], data["zones"]) == (8, 10, 3, 4)
    health = {z["system"]: z["status"] for z in data["system_health"]}
    assert health["Boiler Section"] == "Critical"
    assert health["Production Line"] == "Healthy"
    assert data["insights"][0]["title"] == "Hot work while equipment is outside limits"
    assert data["recent_incidents"][0]["location"] == "Boiler Section"


def test_investigation_correlates_permit_and_equipment(client):
    result = client.get("/api/v1/incidents/1/investigation").json()
    rules = {f["rule"] for f in result["findings"]}
    assert "hot_work_near_abnormal_equipment" in rules
    assert {"reading_over_limit", "maintenance_overdue", "active_permit_in_risky_zone"} <= rules
    assert result["findings"][0]["severity"] == "Critical"
    assert result["zone"]["zone_name"] == "Boiler Section"
    assert [event["kind"] for event in result["timeline"]].count("incident") == 1


def test_calm_zone_has_no_findings(client):
    zone = client.get("/api/v1/zones/2").json()  # Production Line
    assert zone["status"] == "Healthy"
    assert zone["findings"] == []


def test_incident_crud_and_validation(client):
    body = {"title": "Spill", "description": "Oil spill", "severity": "LOW", "worker_id": 1, "zone_id": 2}
    created = client.post("/api/v1/incidents/", json=body)
    assert created.status_code == 201
    incident_id = created.json()["incident_id"]
    assert client.put(f"/api/v1/incidents/{incident_id}", json={"status": "RESOLVED"}).json()["status"] == "RESOLVED"
    assert client.delete(f"/api/v1/incidents/{incident_id}").status_code == 204
    assert client.get(f"/api/v1/incidents/{incident_id}").status_code == 404
    assert client.post("/api/v1/incidents/", json={**body, "worker_id": 999}).status_code == 422
    assert client.post("/api/v1/incidents/", json={**body, "severity": "NOPE"}).status_code == 422


def test_permit_crud_and_duplicate_number(client):
    body = {
        "permit_number": "HT-9000", "permit_type": "HEIGHT_WORK", "description": "Roof inspection",
        "issued_at": "2026-12-13T08:00:00Z", "expires_at": "2026-12-13T14:00:00Z",
        "worker_id": 4, "zone_id": 2,
    }
    created = client.post("/api/v1/permits/", json=body)
    assert created.status_code == 201
    assert created.json()["status"] == "PENDING"
    assert client.post("/api/v1/permits/", json=body).status_code == 409
    permit_id = created.json()["permit_id"]
    assert client.put(f"/api/v1/permits/{permit_id}", json={"status": "APPROVED"}).json()["status"] == "APPROVED"
    assert client.delete(f"/api/v1/permits/{permit_id}").status_code == 204


def test_graph_links_every_entity(client):
    graph = client.get("/api/v1/context/graph").json()
    kinds = {n["type"] for n in graph["nodes"]}
    assert kinds == {"zone", "machine", "sensor", "worker", "permit", "incident"}
    ids = {n["id"] for n in graph["nodes"]}
    assert all(e["source"] in ids and e["target"] in ids for e in graph["edges"])
    assert any(n["alert"] and n["type"] == "sensor" for n in graph["nodes"])
