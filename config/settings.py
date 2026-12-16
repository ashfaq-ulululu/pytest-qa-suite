from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    """Central test environment configuration loaded from environment variables."""

    ui_base_url: str = os.getenv("UI_BASE_URL", "https://www.saucedemo.com")
    api_base_url: str = os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com")
    standard_user: str = os.getenv("TEST_USER", "standard_user")
    locked_user: str = os.getenv("LOCKED_USER", "locked_out_user")
    password: str = os.getenv("TEST_PASSWORD", "secret_sauce")
    default_timeout_ms: int = int(os.getenv("DEFAULT_TIMEOUT_MS", "10000"))


settings = Settings()
