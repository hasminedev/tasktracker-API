import pytest

from app import create_app
from app.tasks import _tasks


@pytest.fixture
def client():
    _tasks.clear()
    app = create_app({"TESTING": True})
    with app.test_client() as test_client:
        yield test_client
    _tasks.clear()


def test_delete_existing_task(client):
    response = client.post("/tasks", json={"title": "Task to delete"})
    task_id = response.get_json()["id"]

    response = client.delete(f"/tasks/{task_id}")

    assert response.status_code == 204
    assert response.data == b""

    tasks = client.get("/tasks").get_json()
    assert all(task["id"] != task_id for task in tasks)


def test_delete_nonexistent_task_returns_404(client):
    response = client.delete("/tasks/42")

    assert response.status_code == 404


def test_delete_task_twice_returns_404(client):
    response = client.post("/tasks", json={"title": "Temporary task"})
    task_id = response.get_json()["id"]

    first_delete = client.delete(f"/tasks/{task_id}")
    second_delete = client.delete(f"/tasks/{task_id}")

    assert first_delete.status_code == 204
    assert second_delete.status_code == 404
