from selenium.webdriver.common.by import By
from .base_page import BasePage


class CheckoutCompletePage(BasePage):
    # Locators
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")

    def get_confirmation_message(self):
        # Retrieves the text of the purchase confirmation header
        return self.get_text(self.COMPLETE_HEADER)