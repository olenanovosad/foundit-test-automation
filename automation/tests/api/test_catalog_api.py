"""Verify catalog API responses and access restrictions."""

import httpx
import pytest

@pytest.mark.regression
def test_catalog_unauthorized(base_url):
    """Verify that unauthenticated users cannot access the admin catalog."""

    response = httpx.get(f"{base_url}/api/admin/items", timeout=5)

    assert response.status_code == 401
    assert response.json() == {"error": "Unauthorized"}

@pytest.mark.regression
@pytest.mark.catalog
def test_get_catalog_items(authenticated_client):
    """Verify that an authenticated administrator can retrieve catalog items."""
   
    response = authenticated_client.get("/api/admin/items")

    assert response.status_code == 200

    body = response.json()

    assert "items" in body
    assert "pagination" in body
    assert isinstance(body["items"], list)
    assert body["pagination"]["totalItems"] == 5
    assert len(body["items"]) == 5

@pytest.mark.regression
@pytest.mark.catalog
def test_filter_catalog_by_category(authenticated_client):
    """Verify that the API returns only items from the selected category."""
    
    params = {"category": "Electronics"}
    response = authenticated_client.get("/api/admin/items",params=params)

    assert response.status_code == 200

    body = response.json()

    assert len(body["items"]) == 2

    for item in body["items"]:
        assert item["category"] == "Electronics"





