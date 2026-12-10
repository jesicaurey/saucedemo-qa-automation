from decimal import Decimal

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CheckoutPage:
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    ERROR_MESSAGE = (By.CSS_SELECTOR, '[data-test="error"]')
    ITEMS = (By.CLASS_NAME, "cart_item")
    SUBTOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    TAX = (By.CLASS_NAME, "summary_tax_label")
    TOTAL = (By.CLASS_NAME, "summary_total_label")
    FINISH_BUTTON = (By.ID, "finish")
    CONFIRMATION = (By.CLASS_NAME, "complete-header")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def wait_until_loaded(self):
        return self.wait.until(EC.visibility_of_element_located(self.FIRST_NAME))

    def enter_information(self, first_name, last_name, postal_code):
        for locator, value in (
            (self.FIRST_NAME, first_name),
            (self.LAST_NAME, last_name),
            (self.POSTAL_CODE, postal_code),
        ):
            field = self.wait.until(EC.visibility_of_element_located(locator))
            # Update React-controlled inputs through their native setter and input event.
            self.driver.execute_script(
                """
                const input = arguments[0];
                const value = arguments[1];
                const setter = Object.getOwnPropertyDescriptor(
                    window.HTMLInputElement.prototype, "value"
                ).set;
                setter.call(input, value);
                input.dispatchEvent(new Event("input", { bubbles: true }));
                input.dispatchEvent(new Event("change", { bubbles: true }));
                """,
                field,
                value,
            )
            self.wait.until(lambda _driver: field.get_attribute("value") == value)

    def continue_to_summary(self):
        continue_button = self.wait.until(
            EC.element_to_be_clickable(self.CONTINUE_BUTTON)
        )
        self.driver.execute_script("arguments[0].click()", continue_button)

    def error_message(self):
        return self.wait.until(EC.visibility_of_element_located(self.ERROR_MESSAGE)).text

    def product_names(self):
        items = self.wait.until(EC.presence_of_all_elements_located(self.ITEMS))
        return [
            item.find_element(By.CLASS_NAME, "inventory_item_name").text
            for item in items
        ]

    def subtotal(self):
        return self._amount(self.SUBTOTAL)

    def tax(self):
        return self._amount(self.TAX)

    def total(self):
        return self._amount(self.TOTAL)

    def finish_order(self):
        finish_button = self.wait.until(EC.element_to_be_clickable(self.FINISH_BUTTON))
        self.driver.execute_script("arguments[0].click()", finish_button)
        return self.wait.until(EC.visibility_of_element_located(self.CONFIRMATION)).text

    def _amount(self, locator):
        text = self.wait.until(EC.visibility_of_element_located(locator)).text
        return Decimal(text.rsplit("$", 1)[1])
