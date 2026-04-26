from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_homepage_renders():
    response = client.get("/")

    assert response.status_code == 200
    assert "DevOps Practice KIU" in response.text


def test_healthz_returns_ok():
    response = client.get("/healthz")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "ok"
    assert data["service"] == app.title
    assert "started_at" in data
    assert "timestamp" in data
    assert "uptime_seconds" in data
    assert isinstance(data["uptime_seconds"], int)