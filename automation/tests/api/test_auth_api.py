import httpx
import pytest

@pytest.mark.regression
@pytest.mark.authentication
def test_valid_api_login(base_url, admin_username, admin_password):
    """Verify successful administrator authentication through the API."""
    data = {"username": admin_username, "password": admin_password}
    response = httpx.post(f"{base_url}/api/auth/login",json=data, timeout=5)

    assert response.status_code == 200

    body = response.json()

    assert body["success"] is True
    assert body["username"] == admin_username

@pytest.mark.regression
@pytest.mark.authentication
def test_invalid_api_login(base_url, admin_username):
    """Verify that the API rejects an incorrect password."""    

    data = {"username": admin_username, "password":"incorrect2"}
    response = httpx.post(f"{base_url}/api/auth/login", json=data, timeout=5)

    assert response.status_code == 401
    assert response.json() == {"error": "Invalid credentials"}
