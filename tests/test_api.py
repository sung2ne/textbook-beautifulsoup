from fastapi.testclient import TestClient
from src.api import app


client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_targets_list():
    response = client.get("/targets")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_create_target_requires_auth():
    response = client.post("/targets", json={
        "url": "https://example.com/p/1",
        "nickname": "test",
    })
    assert response.status_code == 422  # API Key 없음
