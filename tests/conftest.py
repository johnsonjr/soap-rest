import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture()
def client() -> TestClient:
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture()
def auth_headers(client: TestClient) -> dict[str, str]:
    response = client.post(
        "/api/v1/auth/demo-login",
        json={"email": "demo@example.com", "full_name": "Demo User"},
    )
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}
