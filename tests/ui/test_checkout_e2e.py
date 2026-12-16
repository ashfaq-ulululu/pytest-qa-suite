from __future__ import annotations

import pytest
from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage


@pytest.mark.ui
@pytest.mark.smoke
def test_end_to_end_checkout_flow(authenticated_page: InventoryPage) -> None:
    authenticated_page.add_item_by_slug("sauce-labs-backpack")
    authenticated_page.go_to_cart()

    cart_page = CartPage(authenticated_page.page)
    assert "Sauce Labs Backpack" in cart_page.get_cart_item_names()
    cart_page.proceed_to_checkout()

    checkout_page = CheckoutPage(authenticated_page.page)
    checkout_page.fill_customer_info(
        first_name="Alex",
        last_name="QA",
        postal_code="10001",
    )
    checkout_page.complete_order()

    expect(checkout_page.complete_header).to_be_visible()
    assert checkout_page.get_confirmation_heading() == "Thank you for your order!"


@pytest.mark.ui
def test_checkout_requires_postal_code(authenticated_page: InventoryPage) -> None:
    authenticated_page.add_item_by_slug("sauce-labs-backpack")
    authenticated_page.go_to_cart()

    cart_page = CartPage(authenticated_page.page)
    cart_page.proceed_to_checkout()

    checkout_page = CheckoutPage(authenticated_page.page)
    checkout_page.fill_customer_info(first_name="Alex", last_name="QA", postal_code="")

    expect(checkout_page.error_banner).to_be_visible()
    assert "postal code is required" in checkout_page.error_banner.inner_text().lower()
