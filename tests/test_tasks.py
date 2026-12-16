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


def test_task_ids_restart_from_one(client):
    response = client.post("/tasks", json={"title": "First task"})

    assert response.status_code == 201
    assert response.get_json()["id"] == 1
