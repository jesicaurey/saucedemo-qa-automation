from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CartPage:
    TITLE = (By.CSS_SELECTOR, '[data-test="title"]')
    ITEMS = (By.CLASS_NAME, "cart_item")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def product_names(self):
        self.wait.until(EC.visibility_of_element_located(self.TITLE))
        items = self.driver.find_elements(*self.ITEMS)
        return [
            item.find_element(By.CLASS_NAME, "inventory_item_name").text
            for item in items
        ]

    def wait_for_product(self, name):
        self.wait.until(lambda _driver: name in self.product_names())

    def remove_product(self, name):
        item = self._cart_item(name)
        item.find_element(By.CSS_SELECTOR, "button[data-test^='remove-']").click()
        self.wait.until(lambda _driver: name not in self.product_names())

    def checkout(self):
        self.wait.until(EC.visibility_of_element_located(self.TITLE))
        self.wait.until(EC.presence_of_all_elements_located(self.ITEMS))
        checkout_button = self.wait.until(
            EC.element_to_be_clickable(self.CHECKOUT_BUTTON)
        )
        self.driver.execute_script("arguments[0].click()", checkout_button)
        self.wait.until(EC.url_contains("checkout-step-one.html"))

    def continue_shopping(self):
        continue_button = self.wait.until(
            EC.element_to_be_clickable(self.CONTINUE_SHOPPING_BUTTON)
        )
        self.driver.execute_script("arguments[0].click()", continue_button)
        self.wait.until(EC.url_contains("inventory.html"))

    def _cart_item(self, name):
        for item in self.driver.find_elements(*self.ITEMS):
            product_name = item.find_element(By.CLASS_NAME, "inventory_item_name").text
            if product_name == name:
                return item
        raise ValueError(f"Product not found in cart: {name}")
