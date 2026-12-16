from __future__ import annotations

from typing import List

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage


class InventoryPage(BasePage):
    """Page Object for the product catalog and sorting controls."""

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.inventory_list: Locator = page.locator(".inventory_list")
        self.item_names: Locator = page.locator(".inventory_item_name")
        self.item_prices: Locator = page.locator(".inventory_item_price")
        self.sort_select: Locator = page.locator(".product_sort_container")
        self.cart_badge: Locator = page.locator(".shopping_cart_badge")
        self.cart_link: Locator = page.locator(".shopping_cart_link")

    def add_item_by_slug(self, item_slug: str) -> None:
        self.page.locator(f'[data-test="add-to-cart-{item_slug}"]').click()

    def sort_by(self, option_value: str) -> None:
        """Sort products using values: 'az', 'za', 'lohi', 'hilo'."""
        self.sort_select.select_option(option_value)

    def get_item_names(self) -> List[str]:
        return [text.strip() for text in self.item_names.all_inner_texts()]

    def get_item_prices(self) -> List[float]:
        raw_prices = self.item_prices.all_inner_texts()
        return [float(price.strip().lstrip("$")) for price in raw_prices]

    def get_cart_count(self) -> int:
        if not self.cart_badge.is_visible():
            return 0
        return int(self.cart_badge.inner_text().strip())

    def go_to_cart(self) -> None:
        self.cart_link.click()
