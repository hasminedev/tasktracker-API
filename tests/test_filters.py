def test_filter_completed_tasks(client):
    first = client.post("/tasks", json={"title": "Completed task"})
    client.post("/tasks", json={"title": "Pending task"})

    completed_id = first.get_json()["id"]
    client.patch(f"/tasks/{completed_id}/complete")

    response = client.get("/tasks?done=true")

    assert response.status_code == 200
    assert len(response.get_json()) == 1
    assert response.get_json()[0]["title"] == "Completed task"


def test_filter_pending_tasks(client):
    first = client.post("/tasks", json={"title": "Completed task"})
    client.post("/tasks", json={"title": "Pending task"})

    completed_id = first.get_json()["id"]
    client.patch(f"/tasks/{completed_id}/complete")

    response = client.get("/tasks?done=false")

    assert response.status_code == 200
    assert len(response.get_json()) == 1
    assert response.get_json()[0]["title"] == "Pending task"


def test_filter_with_no_matches_returns_empty_list(client):
    response = client.get("/tasks?done=true")

    assert response.status_code == 200
    assert response.get_json() == []
