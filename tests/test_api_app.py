"""Offline tests for the calculator API endpoint."""

import pytest
from fastapi.testclient import TestClient

from automate_connector.api.app import app

URL = "/api/v1/calculator/add"
client = TestClient(app)


def post_raw(body: str):
    return client.post(URL, content=body, headers={"content-type": "application/json"})


def test_integer_addition():
    r = client.post(URL, json={"a": 10, "b": 20})
    assert r.status_code == 200
    assert r.json() == {"result": 30}
    assert type(r.json()["result"]) is int


def test_float_addition():
    r = client.post(URL, json={"a": 1.5, "b": 2.25})
    assert r.status_code == 200
    assert r.json() == {"result": 3.75}
    assert type(r.json()["result"]) is float


def test_mixed_int_float_addition():
    r = client.post(URL, json={"a": 1, "b": 2.5})
    assert r.status_code == 200
    assert r.json() == {"result": 3.5}
    assert type(r.json()["result"]) is float


def test_negative_and_decimal_numbers():
    r = client.post(URL, json={"a": -5, "b": 2.5})
    assert r.status_code == 200
    assert r.json() == {"result": -2.5}
    r = client.post(URL, json={"a": -3, "b": -4})
    assert r.json() == {"result": -7}
    assert type(r.json()["result"]) is int


def test_integer_result_type_preserved():
    r = client.post(URL, json={"a": 0, "b": 0})
    assert r.json() == {"result": 0}
    assert type(r.json()["result"]) is int


def test_response_shape_exact():
    r = client.post(URL, json={"a": 1, "b": 2})
    assert r.headers["content-type"].startswith("application/json")
    assert set(r.json().keys()) == {"result"}


@pytest.mark.parametrize(
    "body",
    [
        {"a": 10},
        {"b": 20},
        {},
    ],
)
def test_missing_inputs_return_422(body):
    assert client.post(URL, json=body).status_code == 422


def test_empty_body_returns_422():
    assert post_raw("").status_code == 422


@pytest.mark.parametrize(
    "value",
    ["10", "abc", True, False, None, [1], {"x": 1}],
)
def test_invalid_types_return_422(value):
    assert client.post(URL, json={"a": value, "b": 1}).status_code == 422
    assert client.post(URL, json={"a": 1, "b": value}).status_code == 422


@pytest.mark.parametrize("literal", ["NaN", "Infinity", "-Infinity"])
def test_nan_and_infinity_raw_literals_return_422(literal):
    assert post_raw('{"a": %s, "b": 1}' % literal).status_code == 422
    assert post_raw('{"a": 1, "b": %s}' % literal).status_code == 422


@pytest.mark.parametrize("literal", ["NaN", "Infinity", "-Infinity"])
def test_nan_and_infinity_strings_return_422(literal):
    assert client.post(URL, json={"a": literal, "b": 1}).status_code == 422


def test_get_not_allowed():
    assert client.get(URL).status_code == 405


def test_unknown_path_returns_404():
    assert client.post("/api/v1/calculator/subtract", json={"a": 1, "b": 2}).status_code == 404
