import pytest
from fastapi.testclient import TestClient

from main import create_app


@pytest.fixture
def client():
    with TestClient(create_app()) as session:
        yield session


def test_health(client):
    assert client.get("/").json() == {"status": "ok"}


def test_task_lifecycle(client):
    assert client.get("/tasks").json() == []
    result = client.post("/tasks", json={"title": "  Проверить CI  "})
    assert result.status_code == 201
    assert result.json() == {"id": 1, "title": "Проверить CI"}
    assert client.get("/tasks").json() == [result.json()]
    assert client.delete("/tasks/1").status_code == 204
    assert client.get("/tasks").json() == []
    assert client.delete("/tasks/1").status_code == 404


@pytest.mark.parametrize("title", ["", "   ", "a" * 121])
def test_invalid_title(client, title):
    assert client.post("/tasks", json={"title": title}).status_code == 422
    assert client.get("/tasks").json() == []
