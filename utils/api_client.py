from __future__ import annotations

from typing import Any, Dict, Optional

import httpx

from config.settings import settings


class APIClient:
    """Thin HTTPX wrapper for clean, repeatable REST API contract tests."""

    def __init__(self, base_url: str = settings.api_base_url, timeout: float = 10.0) -> None:
        self._client = httpx.Client(
            base_url=base_url.rstrip("/"),
            timeout=timeout,
            headers={"Accept": "application/json", "Content-Type": "application/json"},
        )

    def get(self, path: str, params: Optional[Dict[str, Any]] = None) -> httpx.Response:
        return self._client.get(path, params=params)

    def post(self, path: str, payload: Dict[str, Any]) -> httpx.Response:
        return self._client.post(path, json=payload)

    def delete(self, path: str) -> httpx.Response:
        return self._client.delete(path)

    def close(self) -> None:
        self._client.close()

    def __enter__(self) -> "APIClient":
        return self

    def __exit__(self, *_: object) -> None:
        self.close()
