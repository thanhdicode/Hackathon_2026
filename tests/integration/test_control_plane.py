"""Integration test: control plane → orchestrator.

Verifies the FastAPI app can be imported and has the required endpoints.
"""

from fastapi.testclient import TestClient

from autoqa_control_plane.api import app


def test_api_has_required_endpoints() -> None:
    client = TestClient(app)

    # Check OpenAPI schema includes all required paths
    response = client.get("/openapi.json")
    assert response.status_code == 200
    schema = response.json()
    paths = set(schema.get("paths", {}).keys())
    assert "/api/runs" in paths
    assert "/api/runs/{run_id}" in paths
    assert "/api/runs/{run_id}/events" in paths
    assert "/api/runs/{run_id}/artifacts" in paths


def test_get_nonexistent_run_returns_404() -> None:
    client = TestClient(app)
    response = client.get("/api/runs/nonexistent-id")
    assert response.status_code == 404


def test_get_nonexistent_run_events_returns_404() -> None:
    client = TestClient(app)
    response = client.get("/api/runs/nonexistent-id/events")
    assert response.status_code == 404
