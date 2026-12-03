"""Tests for the FastAPI items server."""

from fastapi.testclient import TestClient

from automate_connector.api.main import create_app


def make_client() -> TestClient:
    return TestClient(create_app())


def test_root_returns_welcome_message() -> None:
    response = make_client().get("/")
    assert response.status_code == 200
    assert "Welcome" in response.json()["message"]


def test_health_returns_ok() -> None:
    response = make_client().get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_list_items_returns_seeded_items() -> None:
    body = make_client().get("/api/v1/items").json()
    assert body["count"] == len(body["items"]) == 2
    assert body["items"][0]["name"] == "Sample widget"


def test_get_item_returns_existing_item() -> None:
    response = make_client().get("/api/v1/items/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1
    assert response.json()["name"] == "Sample widget"


def test_get_item_missing_returns_404() -> None:
    client = make_client()
    for item_id in (999, 0, -1):
        response = client.get(f"/api/v1/items/{item_id}")
        assert response.status_code == 404
        assert "not found" in response.json()["detail"]


def test_get_item_non_integer_id_returns_422() -> None:
    response = make_client().get("/api/v1/items/abc")
    assert response.status_code == 422


def test_create_item_returns_201_and_is_retrievable() -> None:
    client = make_client()
    payload = {"name": "New thing", "description": "desc", "price": 5}
    response = client.post("/api/v1/items", json=payload)
    assert response.status_code == 201
    created = response.json()
    assert created["id"] == 3
    assert created["name"] == "New thing"
    assert created["price"] == 5

    fetched = client.get(f"/api/v1/items/{created['id']}")
    assert fetched.status_code == 200
    assert fetched.json() == created


def test_create_item_without_description_is_allowed() -> None:
    response = make_client().post("/api/v1/items", json={"name": "Bare", "price": 0})
    assert response.status_code == 201
    assert response.json()["description"] is None


def test_create_item_invalid_payload_returns_422() -> None:
    client = make_client()
    invalid_payloads = [
        {"price": 1.0},
        {"name": "", "price": 1.0},
        {"name": "x", "price": -1},
        {"name": "x", "price": "not-a-number"},
    ]
    for payload in invalid_payloads:
        response = client.post("/api/v1/items", json=payload)
        assert response.status_code == 422, payload


def test_stores_are_isolated_per_app() -> None:
    first = make_client()
    first.post("/api/v1/items", json={"name": "Only here", "price": 1})
    second = make_client()
    assert len(second.get("/api/v1/items").json()["items"]) == 2
