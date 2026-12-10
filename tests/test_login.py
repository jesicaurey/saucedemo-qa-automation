import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.data import read_login_cases
from utils.logger import logger


LOGIN_CASES = read_login_cases()


@pytest.mark.ui
@pytest.mark.parametrize(
    "username,password,expected_message",
    LOGIN_CASES,
    ids=[case[0] for case in LOGIN_CASES],
)
def test_login(driver, username, password, expected_message):
    logger.info("Testing login for user %s", username)
    login_page = LoginPage(driver).open().login(username, password)

    if expected_message:
        assert expected_message in login_page.error_message()
        return

    inventory_page = InventoryPage(driver)
    assert "inventory.html" in driver.current_url
    assert inventory_page.title() == "Products"
