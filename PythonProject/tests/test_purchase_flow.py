import pytest
from page_objects.login_page import LoginPage
from page_objects.products_page import ProductsPage
from page_objects.cart_page import CartPage
from page_objects.checkout_first_step import CheckoutStepOnePage
from page_objects.checkout_second_step import CheckoutStepTwoPage
from page_objects.checkout_complete import CheckoutCompletePage
from selenium.webdriver.common.by import By  # Imported for product locators

# Test Data
USERNAME = "standard_user"
PASSWORD = "secret_sauce"
FIRST_NAME = "Test"
LAST_NAME = "User"
ZIP_CODE = "90210"
PRODUCT_NAME_1 = "Sauce Labs Backpack"
PRODUCT_NAME_2 = "Sauce Labs Bike Light"


def test_successful_product_purchase(driver, base_url):
    """
    Automates the full product purchase flow and verifies the final confirmation.
    """
    # Page Initialization
    login_page = LoginPage(driver)
    inventory_page = ProductsPage(driver)
    cart_page = CartPage(driver)
    checkout_one = CheckoutStepOnePage(driver)
    checkout_two = CheckoutStepTwoPage(driver)
    checkout_complete = CheckoutCompletePage(driver)

    # Login
    login_page.open()
    login_page.login(USERNAME, PASSWORD)

    # Login Verification by checking inventory page has loaded
    assert "inventory" in driver.current_url

    # Add Products to Cart
    inventory_page.add_product_to_cart(inventory_page.ADD_TO_CART_BUTTON_1)
    inventory_page.add_product_to_cart(inventory_page.ADD_TO_CART_BUTTON_2)

    # Go to Cart and Verify Items
    inventory_page.go_to_cart()
    assert driver.current_url.endswith("cart.html")

    item_names = cart_page.get_item_names()
    assert cart_page.get_cart_items_count() == 2, "Should be 2 items in the cart."
    assert PRODUCT_NAME_1 in item_names, f"'{PRODUCT_NAME_1}' not found in cart."
    assert PRODUCT_NAME_2 in item_names, f"'{PRODUCT_NAME_2}' not found in cart."

    # Proceed to Checkout - Step One
    cart_page.click_checkout()
    assert driver.current_url.endswith("checkout-step-one.html")

    checkout_one.enter_user_details(FIRST_NAME, LAST_NAME, ZIP_CODE)
    checkout_one.click_continue()

    # Proceed to Checkout - Step Two (Overview)
    assert driver.current_url.endswith("checkout-step-two.html")
    checkout_two.click_finish()

    # Verify Purchase Completion
    assert driver.current_url.endswith("checkout-complete.html")
    confirmation_message = checkout_complete.get_confirmation_message()

    expected_message = "Thank you for your order!"
    assert confirmation_message == expected_message, \
        f"Expected message '{expected_message}' but got '{confirmation_message}'"