import pytest

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage


@pytest.mark.ui
def test_product_can_be_removed_from_cart(logged_in_driver):
    inventory_page = InventoryPage(logged_in_driver)
    inventory_page.add_product("Sauce Labs Backpack")
    inventory_page.open_cart()

    cart_page = CartPage(logged_in_driver)
    cart_page.wait_for_product("Sauce Labs Backpack")
    assert cart_page.product_names() == ["Sauce Labs Backpack"]

    cart_page.remove_product("Sauce Labs Backpack")
    assert cart_page.product_names() == []
    assert inventory_page.cart_count() == 0


@pytest.mark.ui
def test_continue_shopping_returns_to_inventory(logged_in_driver):
    inventory_page = InventoryPage(logged_in_driver)
    inventory_page.open_cart()

    CartPage(logged_in_driver).continue_shopping()

    assert "inventory.html" in logged_in_driver.current_url
