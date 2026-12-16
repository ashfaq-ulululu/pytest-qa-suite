from __future__ import annotations

import pytest
from playwright.sync_api import Page, expect

from config.settings import settings
from pages.login_page import LoginPage


@pytest.mark.ui
@pytest.mark.smoke
def test_standard_user_can_login(page: Page) -> None:
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(settings.standard_user, settings.password)

    expect(page).to_have_url(f"{settings.ui_base_url}/inventory.html")


@pytest.mark.ui
def test_locked_out_user_sees_clear_error(page: Page) -> None:
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(settings.locked_user, settings.password)

    expect(login_page.error_banner).to_be_visible()
    assert "locked out" in login_page.get_error_text().lower()


@pytest.mark.ui
@pytest.mark.parametrize(
    ("username", "password", "expected_fragment"),
    [
        ("", "secret_sauce", "username is required"),
        ("standard_user", "", "password is required"),
        ("wrong_user", "wrong_pass", "do not match"),
    ],
)
def test_invalid_login_validation(
    page: Page,
    username: str,
    password: str,
    expected_fragment: str,
) -> None:
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(username, password)

    expect(login_page.error_banner).to_be_visible()
    assert expected_fragment in login_page.get_error_text().lower()
