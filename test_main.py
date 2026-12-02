from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_welcome_endpoint_returns_service_information() -> None:
    response = client.get("/")

    assert response.status_code == 200
    body = response.json()
    assert body["message"] == "Welcome to the SafeAI DevOps Service!"
    assert body["service"] == "SafeAI DevOps Service"
    assert body["version"] == "1.0.0"
    assert body["docs"] == "/docs"


def test_health_endpoint_reports_healthy() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}
