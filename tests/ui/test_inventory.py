from __future__ import annotations

import pytest

from pages.inventory_page import InventoryPage


@pytest.mark.ui
def test_inventory_sorts_prices_low_to_high(authenticated_page: InventoryPage) -> None:
    authenticated_page.sort_by("lohi")
    prices = authenticated_page.get_item_prices()

    assert len(prices) > 0
    assert prices == sorted(prices)


@pytest.mark.ui
def test_inventory_sorts_names_z_to_a(authenticated_page: InventoryPage) -> None:
    authenticated_page.sort_by("za")
    names = authenticated_page.get_item_names()

    assert len(names) > 0
    assert names == sorted(names, reverse=True)


@pytest.mark.ui
def test_adding_multiple_items_updates_cart_badge(authenticated_page: InventoryPage) -> None:
    assert authenticated_page.get_cart_count() == 0

    authenticated_page.add_item_by_slug("sauce-labs-backpack")
    authenticated_page.add_item_by_slug("sauce-labs-bike-light")

    assert authenticated_page.get_cart_count() == 2
