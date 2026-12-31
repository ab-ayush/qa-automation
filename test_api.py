import requests as req
import pytest

@pytest.fixture
def base_url():
    return "https://jsonplaceholder.typicode.com"

@pytest.mark.smoke
@pytest.mark.api
def test_get_single_post(base_url):
    res = req.get(f"{base_url}/posts/1")
    assert res.status_code == 200
    assert res.json()["id"] == 1

@pytest.mark.api
@pytest.mark.parametrize("path, expected_status", [
    ("/posts/9999", 404),
    ("/users/1", 200),
    ("/users/9999", 404),
    ("/albums/1", 200),
    ("/todos/1", 200),
])
def test_status_codes(base_url, path, expected_status):
    res =req.get(f"{base_url}{path}")
    assert res.status_code == expected_status

@pytest.mark.api
def test_create_post(base_url):
    new_post = {
        "title": "My first API post",
        "body": "Leaning QA",
        "userId": 1
        }
    res = req.post(f"{base_url}/posts", json = new_post)
    assert res.status_code == 201
    assert res.json()["title"] == "My first API post"