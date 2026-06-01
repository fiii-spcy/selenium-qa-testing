# pages/inventory_page.py
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class InventoryPage(BasePage):
    URL = "https://www.saucedemo.com/inventory.html"

    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")

    ADD_BACKPACK = (By.ID, "add-to-cart-sauce-labs-backpack")
    ADD_BIKE_LIGHT = (By.ID, "add-to-cart-sauce-labs-bike-light")
    ADD_BOLT_TSHIRT = (By.ID, "add-to-cart-sauce-labs-bolt-t-shirt")

    REMOVE_BACKPACK = (By.ID, "remove-sauce-labs-backpack")

    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")

    MENU_BTN = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def is_on_inventory_page(self):
        try:
            self.wait.until(EC.url_contains("inventory"))
            return True
        except Exception:
            return False

    def get_product_count(self):
        return len(self.driver.find_elements(*self.PRODUCT_NAMES))

    def sort_by(self, option):
        Select(self.find(self.SORT_DROPDOWN)).select_by_value(option)

    def get_prices(self):
        price_elements = self.driver.find_elements(*self.PRODUCT_PRICES)
        prices = []

        for element in price_elements:
            prices.append(float(element.text.replace("$", "")))

        return prices

    def add_first_product_to_cart(self):
        self.js_click(self.ADD_BACKPACK)

    def add_products_to_cart(self, amount):
        products = [
            self.ADD_BACKPACK,
            self.ADD_BIKE_LIGHT,
            self.ADD_BOLT_TSHIRT,
        ]

        for locator in products[:amount]:
            self.js_click(locator)

        self.wait.until(
            lambda driver: self.get_cart_count() == amount
        )

    def remove_first_product_from_cart(self):
        self.js_click(self.REMOVE_BACKPACK)

        self.wait.until(
            lambda driver: self.get_cart_count() == 2
        )

    def get_cart_count(self):
        try:
            return int(self.get_text(self.CART_BADGE))
        except Exception:
            return 0

    def go_to_cart(self):
        self.js_click(self.CART_ICON)
        self.wait.until(EC.url_contains("cart"))

    def logout(self):
        self.js_click(self.MENU_BTN)
        self.wait.until(EC.visibility_of_element_located(self.LOGOUT_LINK))
        self.js_click(self.LOGOUT_LINK)