from fastapi.testclient import TestClient


def test_demo_login_returns_token(client: TestClient) -> None:
    response = client.post(
        "/api/v1/auth/demo-login",
        json={"email": "demo@example.com", "full_name": "Demo User"},
    )

    assert response.status_code == 200
    assert response.json()["access_token"] == "demo-token"


def test_protected_route_rejects_missing_token(client: TestClient) -> None:
    response = client.get("/api/v1/tasks")

    assert response.status_code == 401
    assert response.json()["detail"] == "Missing or invalid demo token."
