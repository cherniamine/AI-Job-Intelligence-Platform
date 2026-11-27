from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient

from app.core.config import Settings
from app.main import create_app


@pytest.fixture
def client(unreachable_settings: Settings) -> Iterator[TestClient]:
    app = create_app(unreachable_settings)

    @app.get("/_test/boom")
    def boom() -> None:
        raise RuntimeError("internal secret detail")

    @app.get("/_test/typed")
    def typed(limit: int) -> int:
        return limit

    with TestClient(app) as test_client:
        yield test_client


def test_liveness_does_not_depend_on_the_database(client: TestClient) -> None:
    response = client.get("/health/live")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_readiness_returns_503_when_database_is_down(client: TestClient) -> None:
    response = client.get("/health/ready")
    assert response.status_code == 503
    assert response.json()["status"] == "degraded"


def test_system_status_reports_degraded_without_leaking_details(client: TestClient) -> None:
    response = client.get("/api/v1/system/status")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "degraded"
    assert [check["status"] for check in body["checks"]] == ["error"] * 3
    assert "not-a-real-secret" not in response.text
    assert "127.0.0.1" not in response.text


def test_unhandled_error_returns_generic_envelope(client: TestClient) -> None:
    response = client.get("/_test/boom")
    assert response.status_code == 500
    error = response.json()["error"]
    assert error["code"] == "internal_error"
    assert error["request_id"] == response.headers["X-Request-ID"]
    assert "internal secret detail" not in response.text


def test_validation_error_does_not_echo_the_input(client: TestClient) -> None:
    response = client.get("/_test/typed", params={"limit": "private-value"})
    assert response.status_code == 422
    assert response.json()["error"]["details"][0]["field"] == "query.limit"
    assert "private-value" not in response.text


def test_unknown_route_uses_the_error_envelope(client: TestClient) -> None:
    response = client.get("/api/v1/does-not-exist")
    assert response.status_code == 404
    assert response.json()["error"]["code"] == "not_found"


def test_safe_request_id_is_propagated(client: TestClient) -> None:
    response = client.get("/health/live", headers={"X-Request-ID": "abc-123"})
    assert response.headers["X-Request-ID"] == "abc-123"


def test_unsafe_request_id_is_replaced(client: TestClient) -> None:
    response = client.get("/health/live", headers={"X-Request-ID": "bad value!{}"})
    assert response.headers["X-Request-ID"] != "bad value!{}"


def test_cors_allows_only_configured_origins(unreachable_settings: Settings) -> None:
    settings = unreachable_settings.model_copy(
        update={"cors_allow_origins": ["http://allowed.test"]}
    )
    with TestClient(create_app(settings)) as client:
        allowed = client.get("/health/live", headers={"Origin": "http://allowed.test"})
        denied = client.get("/health/live", headers={"Origin": "http://other.test"})

    assert allowed.headers["access-control-allow-origin"] == "http://allowed.test"
    assert "access-control-allow-origin" not in denied.headers


def test_docs_can_be_disabled(unreachable_settings: Settings) -> None:
    settings = unreachable_settings.model_copy(update={"api_docs_enabled": False})
    with TestClient(create_app(settings)) as client:
        assert client.get("/api/openapi.json").status_code == 404
