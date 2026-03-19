from fastapi.testclient import TestClient


def test_task_crud_flow(client: TestClient, auth_headers: dict[str, str]) -> None:
    create_response = client.post(
        "/api/v1/tasks",
        headers=auth_headers,
        json={
            "title": "Ship MVP",
            "description": "Release a thin vertical slice.",
            "priority": "high",
            "tags": ["launch", "mvp"],
        },
    )

    assert create_response.status_code == 201
    created_task = create_response.json()

    list_response = client.get("/api/v1/tasks?q=ship", headers=auth_headers)
    assert list_response.status_code == 200
    assert any(task["id"] == created_task["id"] for task in list_response.json()["items"])

    update_response = client.patch(
        f"/api/v1/tasks/{created_task['id']}",
        headers=auth_headers,
        json={"status": "done"},
    )
    assert update_response.status_code == 200
    assert update_response.json()["status"] == "done"

    delete_response = client.delete(f"/api/v1/tasks/{created_task['id']}", headers=auth_headers)
    assert delete_response.status_code == 204

    fetch_deleted_response = client.get(
        f"/api/v1/tasks/{created_task['id']}",
        headers=auth_headers,
    )
    assert fetch_deleted_response.status_code == 404
