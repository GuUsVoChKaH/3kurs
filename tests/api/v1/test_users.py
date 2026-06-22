from fastapi.testclient import TestClient


def test_users_endpoint(client: TestClient):
    response = client.get("/api/v1/users")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) >= 0
