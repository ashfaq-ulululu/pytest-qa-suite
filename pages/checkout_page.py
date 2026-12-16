from __future__ import annotations

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Page Object covering checkout information, overview, and completion steps."""

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.first_name_input: Locator = page.locator('[data-test="firstName"]')
        self.last_name_input: Locator = page.locator('[data-test="lastName"]')
        self.postal_code_input: Locator = page.locator('[data-test="postalCode"]')
        self.continue_button: Locator = page.locator('[data-test="continue"]')
        self.finish_button: Locator = page.locator('[data-test="finish"]')
        self.complete_header: Locator = page.locator(".complete-header")
        self.error_banner: Locator = page.locator('[data-test="error"]')

    def fill_customer_info(self, first_name: str, last_name: str, postal_code: str) -> None:
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.postal_code_input.fill(postal_code)
        self.continue_button.click()

    def complete_order(self) -> None:
        self.finish_button.click()

    def get_confirmation_heading(self) -> str:
        return self.complete_header.inner_text().strip()
