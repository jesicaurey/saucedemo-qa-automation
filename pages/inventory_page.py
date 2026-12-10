from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class InventoryPage:
    TITLE = (By.CSS_SELECTOR, '[data-test="title"]')
    PRODUCTS = (By.CLASS_NAME, "inventory_item")
    EXPECTED_PRODUCT_COUNT = 6
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def wait_until_loaded(self):
        title = self.wait.until(EC.visibility_of_element_located(self.TITLE))
        self.wait.until(
            lambda driver: len(driver.find_elements(*self.PRODUCTS))
            == self.EXPECTED_PRODUCT_COUNT
        )
        return title

    def title(self):
        return self.wait_until_loaded().text

    def product_names(self):
        products = self.wait.until(EC.presence_of_all_elements_located(self.PRODUCTS))
        return [
            product.find_element(By.CLASS_NAME, "inventory_item_name").text
            for product in products
        ]

    def product_price(self, name):
        return self._product_card(name).find_element(
            By.CLASS_NAME, "inventory_item_price"
        ).text

    def add_product(self, name):
        card = self._product_card(name)
        initial_count = self.cart_count()
        button = card.find_element(
            By.CSS_SELECTOR, "button[data-test^='add-to-cart']"
        )
        self.wait.until(lambda _driver: button.is_displayed() and button.is_enabled())
        button.click()
        self.wait.until(lambda _driver: self.cart_count() == initial_count + 1)

    def cart_count(self):
        badges = self.driver.find_elements(*self.CART_BADGE)
        return int(badges[0].text) if badges else 0

    def open_cart(self):
        cart_link = self.wait.until(EC.element_to_be_clickable(self.CART_LINK))
        self.driver.execute_script("arguments[0].click()", cart_link)
        self.wait.until(EC.url_contains("cart.html"))

    def _product_card(self, name):
        self.wait_until_loaded()
        products = self.driver.find_elements(*self.PRODUCTS)
        for product in products:
            product_name = product.find_element(By.CLASS_NAME, "inventory_item_name").text
            if product_name == name:
                return product
        raise ValueError(f"Product not found in inventory: {name}")
