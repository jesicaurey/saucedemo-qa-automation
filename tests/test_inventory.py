import json
from pathlib import Path

import pytest

from pages.inventory_page import InventoryPage


ROOT_DIR = Path(__file__).resolve().parents[1]
with (ROOT_DIR / "data" / "products.json").open(encoding="utf-8") as data_file:
    PRODUCTS = json.load(data_file)


@pytest.mark.ui
def test_inventory_displays_products_and_key_controls(logged_in_driver):
    inventory_page = InventoryPage(logged_in_driver)

    assert inventory_page.title() == "Products"
    assert len(inventory_page.product_names()) == 6
    assert inventory_page.product_price("Sauce Labs Backpack") == "$29.99"
    assert logged_in_driver.find_element(
        *InventoryPage.CART_LINK
    ).is_displayed()


@pytest.mark.ui
@pytest.mark.parametrize("product", PRODUCTS, ids=[item["name"] for item in PRODUCTS])
def test_product_can_be_added_to_cart(logged_in_driver, product):
    inventory_page = InventoryPage(logged_in_driver)
    inventory_page.add_product(product["name"])

    assert inventory_page.cart_count() == 1
