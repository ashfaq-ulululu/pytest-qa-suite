from __future__ import annotations

import pytest

from utils.api_client import APIClient

REQUIRED_POST_KEYS = {"userId", "id", "title", "body"}


@pytest.mark.api
@pytest.mark.smoke
def test_list_posts_returns_valid_schema(api_client: APIClient) -> None:
    response = api_client.get("/posts")
    assert response.status_code == 200

    posts = response.json()
    assert isinstance(posts, list)
    assert len(posts) == 100
    assert REQUIRED_POST_KEYS.issubset(posts[0].keys())


@pytest.mark.api
def test_get_single_post_by_id(api_client: APIClient) -> None:
    response = api_client.get("/posts/1")
    assert response.status_code == 200

    post = response.json()
    assert post["id"] == 1
    assert isinstance(post["title"], str) and len(post["title"]) > 0


@pytest.mark.api
def test_missing_post_returns_404(api_client: APIClient) -> None:
    response = api_client.get("/posts/999999")
    assert response.status_code == 404


@pytest.mark.api
def test_create_post_returns_201_and_echoes_payload(api_client: APIClient) -> None:
    payload = {
        "title": "Playwright QA Contract Test",
        "body": "Verifying POST /posts response contract.",
        "userId": 1,
    }
    response = api_client.post("/posts", payload=payload)
    assert response.status_code == 201

    created = response.json()
    assert created["title"] == payload["title"]
    assert created["userId"] == payload["userId"]
    assert "id" in created


@pytest.mark.api
def test_delete_post_returns_success(api_client: APIClient) -> None:
    response = api_client.delete("/posts/1")
    assert response.status_code == 200
