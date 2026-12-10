from decimal import Decimal

import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage


def _start_checkout(driver):
    inventory_page = InventoryPage(driver)
    inventory_page.add_product("Sauce Labs Backpack")
    inventory_page.open_cart()
    cart_page = CartPage(driver)
    cart_page.wait_for_product("Sauce Labs Backpack")
    cart_page.checkout()
    checkout_page = CheckoutPage(driver)
    checkout_page.wait_until_loaded()
    return checkout_page


@pytest.mark.ui
def test_checkout_requires_first_name(logged_in_driver):
    checkout_page = _start_checkout(logged_in_driver)
    checkout_page.enter_information("", "Tester", "12345")
    checkout_page.continue_to_summary()

    assert "First Name is required" in checkout_page.error_message()


@pytest.mark.ui
def test_complete_purchase(logged_in_driver):
    checkout_page = _start_checkout(logged_in_driver)
    checkout_page.enter_information("QA", "Tester", "12345")
    checkout_page.continue_to_summary()

    assert checkout_page.product_names() == ["Sauce Labs Backpack"]
    assert checkout_page.subtotal() == Decimal("29.99")
    assert checkout_page.total() == checkout_page.subtotal() + checkout_page.tax()
    assert checkout_page.finish_order() == "Thank you for your order!"
