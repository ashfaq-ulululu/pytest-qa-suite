from __future__ import annotations

from pathlib import Path
from typing import Generator

import pytest
from playwright.sync_api import Page

from config.settings import settings
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.api_client import APIClient

ARTIFACTS_DIR = Path("artifacts")


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo) -> Generator[None, None, None]:
    """Attach test phase outcome to the item so fixtures can inspect failures."""
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)


@pytest.fixture(autouse=True)
def capture_screenshot_on_failure(request: pytest.FixtureRequest) -> Generator[None, None, None]:
    """Automatically save a full-page screenshot when any UI test fails."""
    yield
    if "page" not in request.fixturenames:
        return

    rep_call = getattr(request.node, "rep_call", None)
    if rep_call is not None and rep_call.failed:
        page: Page = request.getfixturevalue("page")
        ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)
        safe_name = request.node.nodeid.replace("/", "_").replace("::", "_")
        page.screenshot(path=str(ARTIFACTS_DIR / f"{safe_name}.png"), full_page=True)


@pytest.fixture
def authenticated_page(page: Page) -> InventoryPage:
    """Log in as the standard test user and return the InventoryPage."""
    page.set_default_timeout(settings.default_timeout_ms)
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(settings.standard_user, settings.password)
    return InventoryPage(page)


@pytest.fixture(scope="session")
def api_client() -> Generator[APIClient, None, None]:
    """Reusable session-scoped HTTPX client for API tests."""
    with APIClient() as client:
        yield client
