import pytest


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


def test_create_task_returns_201(client):
    response = client.post("/tasks", json={"title": "Study"})
    assert response.status_code == 201
    assert response.get_json() == {
        "id": 1,
        "title": "Study",
        "done": False,
    }


@pytest.mark.parametrize(
    "payload",
    [{}, {"title": ""}, {"title": "   "}, {"title": 7}],
)
def test_create_task_rejects_invalid_titles(client, payload):
    response = client.post("/tasks", json=payload)
    assert response.status_code == 400


def test_list_tasks_returns_created_tasks(client):
    client.post("/tasks", json={"title": "One"})
    client.post("/tasks", json={"title": "Two"})

    response = client.get("/tasks")

    assert response.status_code == 200
    assert [task["title"] for task in response.get_json()] == ["One", "Two"]


def test_complete_task_marks_it_done(client):
    created = client.post("/tasks", json={"title": "Read"}).get_json()

    response = client.patch(f"/tasks/{created['id']}/complete")

    assert response.status_code == 200
    assert response.get_json()["done"] is True


def test_complete_unknown_task_returns_404(client):
    response = client.patch("/tasks/999/complete")
    assert response.status_code == 404


def test_create_task_strips_title(client):
    response = client.post("/tasks", json={"title": " a "})

    assert response.status_code == 201
    assert response.get_json()["title"] == "a"


def test_create_task_rejects_non_json(client):
    response = client.post("/tasks", data="hello")
    assert response.status_code == 400
def test_get_task_returns_the_task(client):
    created = client.post("/tasks", json={"title": "read"}).get_json()

    response = client.get(f"/tasks/{created['id']}")

    assert response.status_code == 200
    assert response.get_json() == created


def test_get_unknown_task_returns_404(client):
    response = client.get("/tasks/999")
    assert response.status_code == 404
