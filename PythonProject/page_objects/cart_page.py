from selenium.webdriver.common.by import By
from .base_page import BasePage


class CartPage(BasePage):

    # Locators
    CART_ITEM_LABELS = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def get_cart_items_count(self):
        return len(self.driver.find_elements(*self.CART_ITEM_LABELS))

    def get_item_names(self):
        item_elements = self.driver.find_elements(*self.CART_ITEM_LABELS)
        return [element.text for element in item_elements]

    def click_checkout(self):
        self.click_element(self.CHECKOUT_BUTTON)