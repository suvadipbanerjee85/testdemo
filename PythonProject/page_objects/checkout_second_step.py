from selenium.webdriver.common.by import By
from .base_page import BasePage


class CheckoutStepTwoPage(BasePage):
    """Objects for second step of checkout (overview)"""

    # Locators
    FINISH_BUTTON = (By.ID, "finish")

    def click_finish(self):
        self.click_element(self.FINISH_BUTTON)