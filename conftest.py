import base64
from datetime import datetime
from pathlib import Path

import pytest
import pytest_html

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.driver import create_driver


REPORTS_DIR = Path(__file__).parent / "reports"
SCREENSHOTS_DIR = REPORTS_DIR / "screens"
SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)


@pytest.fixture
def driver():
    browser = create_driver()
    try:
        yield browser
    finally:
        browser.quit()


@pytest.fixture
def logged_in_driver(driver):
    LoginPage(driver).open().login("standard_user", "secret_sauce")
    InventoryPage(driver).wait_until_loaded()
    return driver


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when != "call" or not report.failed:
        return

    browser = item.funcargs.get("driver")
    if browser is None:
        return

    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    test_name = item.nodeid.replace("::", "_").replace("/", "_").replace("\\", "_")
    screenshot = SCREENSHOTS_DIR / f"{test_name}-{timestamp}.png"
    browser.save_screenshot(str(screenshot))

    extras = getattr(report, "extras", [])
    image = base64.b64encode(screenshot.read_bytes()).decode("ascii")
    extras.append(pytest_html.extras.image(image, mime_type="image/png"))
    report.extras = extras
