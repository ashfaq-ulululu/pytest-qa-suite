from __future__ import annotations

from typing import List

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage


class CartPage(BasePage):
    """Page Object for the shopping cart review screen."""

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.cart_items: Locator = page.locator(".cart_item")
        self.item_names: Locator = page.locator(".cart_item .inventory_item_name")
        self.checkout_button: Locator = page.locator('[data-test="checkout"]')

    def get_cart_item_names(self) -> List[str]:
        return [name.strip() for name in self.item_names.all_inner_texts()]

    def proceed_to_checkout(self) -> None:
        self.checkout_button.click()
