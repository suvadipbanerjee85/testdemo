from selenium.webdriver.common.by import By
from .base_page import BasePage


class CheckoutStepOnePage(BasePage):
    """Page object for the first step of checkout- user details"""

    # Locators
    FIRST_NAME_FIELD = (By.ID, "first-name")
    LAST_NAME_FIELD = (By.ID, "last-name")
    ZIP_CODE_FIELD = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")

    def enter_user_details(self, first_name, last_name, zip_code):
        self.enter_text(self.FIRST_NAME_FIELD, first_name)
        self.enter_text(self.LAST_NAME_FIELD, last_name)
        self.enter_text(self.ZIP_CODE_FIELD, zip_code)

    def click_continue(self):
        self.click_element(self.CONTINUE_BUTTON)