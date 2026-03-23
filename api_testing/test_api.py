import requests


def test_get_post_details():
    response = requests.get("https://jsonplaceholder.typicode.com/posts/1", timeout=10)

    assert response.status_code == 200

    body = response.json()
    assert body["id"] == 1
    assert body["userId"] == 1
    assert body["title"]
    assert body["body"]
