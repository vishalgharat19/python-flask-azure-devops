import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as test_client:
        yield test_client


def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Welcome to Python Flask Application!" in response.data


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "healthy"


def test_info_endpoint(client):
    response = client.get("/api/info")
    assert response.status_code == 200
    assert response.is_json
    data = response.get_json()
    assert data["application"] == "Flask Azure DevOps Demo"
    assert data["version"] == "1.0.0"


def test_info_uses_configured_environment(client, monkeypatch):
    monkeypatch.setenv("APP_ENV", "production")

    response = client.get("/api/info")

    assert response.status_code == 200
    assert response.get_json()["environment"] == "production"
