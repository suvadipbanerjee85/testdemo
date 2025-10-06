import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import WebDriverException
import os
from datetime import datetime


@pytest.fixture(scope="module")
def driver():
    """
    Sets up the Chrome WebDriver instance
    """
    chrome_options = Options()

    # 1. Command-line Arguments (More Aggressive Suppression)
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-infobars")
    # This argument is key: it tells Chrome to ignore the prompt completely
    chrome_options.add_argument("--disable-save-password-bubble")

    # Optional: Run without a linked profile, which often prevents history/security checks
    chrome_options.add_argument("--guest")

    # 2. Experimental Preferences (The most common way to disable prompts)
    prefs = {
        # Disables the "Do you want to save this password?" bubble
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        # Disables security/safe browsing popups
        "safebrowsing.enabled": True,
        "safebrowsing.disable_download_protection": True
    }
    chrome_options.add_experimental_option("prefs", prefs)

    # Initialize the driver
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=chrome_options)
    driver.implicitly_wait(10)
    driver.maximize_window()

    yield driver

    driver.quit()


@pytest.fixture(scope="module")
def base_url():
    """Fixture for the base URL."""
    return "https://www.saucedemo.com/"


# Hook for Screenshot on Failure

def pytest_runtest_makereport(item, call):
    """
    Pytest hook to capture test results and automatically save a screenshot on failure.
    The screenshot is saved to a 'screenshots' folder in the project root.
    """
    # Only run the logic if the call phase failed and a driver fixture was used
    if call.when == 'call':
        if call.excinfo is not None and item.funcargs.get('driver') is not None:
            driver = item.funcargs['driver']

            # 1. Define and create the screenshots directory
            # Uses the directory where conftest.py resides
            screenshot_dir = os.path.join(item.session.fspath.dirname, "screenshots")
            os.makedirs(screenshot_dir, exist_ok=True)

            # 2. Define a unique filename
            test_name = item.name.replace("/", "_").replace("::", "_")
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = os.path.join(screenshot_dir, f"FAIL_{test_name}_{timestamp}.png")

            # 3. Take the screenshot
            try:
                driver.get_screenshot_as_file(filename)
                print(f"\nScreenshot saved: {filename}")
            except WebDriverException as e:
                # Catch exceptions if the browser has already closed or crashed
                print(f"\nCould not take screenshot for {item.name}: {e}")