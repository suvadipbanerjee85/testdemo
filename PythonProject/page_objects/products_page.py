from selenium.webdriver.common.by import By
from .base_page import BasePage


class ProductsPage(BasePage):
    """Page object for the products page."""

    # Locators
    ADD_TO_CART_BUTTON_1 = (By.ID, "add-to-cart-sauce-labs-backpack")
    ADD_TO_CART_BUTTON_2 = (By.ID, "add-to-cart-sauce-labs-bike-light")
    SHOPPING_CART_LINK = (By.CLASS_NAME, "shopping_cart_link")

    def add_product_to_cart(self, product_locator):
        self.click_element(product_locator)

    def go_to_cart(self):
        self.click_element(self.SHOPPING_CART_LINK)