"""Unit tests for Phase 0 health endpoints, request IDs, and error normalization."""

from __future__ import annotations

from uuid import UUID

from fastapi.testclient import TestClient

from app.core.config import Settings
from app.core.ids import REQUEST_ID_HEADER
from app.main import create_app


def _make_client() -> TestClient:
    settings = Settings(app_env="test", allow_external_llm=False)
    app = create_app(settings=settings)
    return TestClient(app, raise_server_exceptions=False)


def test_health_live_returns_200_and_valid_request_id() -> None:
    client = _make_client()
    response = client.get("/api/v1/health/live")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    request_id = response.headers.get(REQUEST_ID_HEADER)
    assert request_id is not None
    UUID(request_id)


def test_health_live_echoes_valid_uuid_request_id_and_replaces_invalid_one() -> None:
    client = _make_client()
    valid_uuid = "16be23ae-a1cd-4ff3-b51d-e12cbdc75def"

    resp_valid = client.get("/api/v1/health/live", headers={REQUEST_ID_HEADER: valid_uuid})
    assert resp_valid.status_code == 200
    assert resp_valid.headers[REQUEST_ID_HEADER] == valid_uuid

    resp_invalid = client.get("/api/v1/health/live", headers={REQUEST_ID_HEADER: "not-a-uuid"})
    assert resp_invalid.status_code == 200
    assert resp_invalid.headers[REQUEST_ID_HEADER] != "not-a-uuid"
    UUID(resp_invalid.headers[REQUEST_ID_HEADER])


def test_health_ready_stub_returns_503_normalized_error() -> None:
    client = _make_client()
    response = client.get("/api/v1/health/ready")

    assert response.status_code == 503
    payload = response.json()
    assert payload["error"]["code"] == "SERVICE_UNAVAILABLE"
    assert payload["error"]["request_id"] == response.headers[REQUEST_ID_HEADER]
    assert payload["error"]["details"]["checks"] == {
        "postgres": "not_configured",
        "milvus": "not_configured",
        "redis": "not_configured",
    }


def test_no_authless_document_routes_exposed_in_phase_0() -> None:
    client = _make_client()
    response = client.get("/api/v1/documents")

    assert response.status_code == 404
    payload = response.json()
    assert payload["error"]["code"] == "NOT_FOUND"
    UUID(payload["error"]["request_id"])
