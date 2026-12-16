from __future__ import annotations

from playwright.sync_api import Page

from config.settings import settings


class BasePage:
    """Shared base class for Page Objects encapsulating common navigation helpers."""

    def __init__(self, page: Page, base_url: str = settings.ui_base_url) -> None:
        self.page = page
        self.base_url = base_url.rstrip("/")

    def open(self, path: str = "") -> None:
        target = f"{self.base_url}/{path.lstrip('/')}" if path else self.base_url
        self.page.goto(target, wait_until="domcontentloaded")

    @property
    def current_url(self) -> str:
        return self.page.url
