import time
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utility import driver, get_test_data, OUTPUT_DIR

# Define a test ID for this test file
TEST_ID = "s01"


# valid url ,
@pytest.mark.parametrize("app", get_test_data())
def test_take_screenshots(driver, app):
    """Take full page and logo screenshots and store them in the output directory with a test ID."""

    # Create subdirectories for full and logo screenshots within OUTPUT_DIR
    full_screenshots_dir = OUTPUT_DIR / "full_screenshots"
    logo_screenshots_dir = OUTPUT_DIR / "logo_screenshots"
    full_screenshots_dir.mkdir(exist_ok=True)
    logo_screenshots_dir.mkdir(exist_ok=True)

    print(f"\n[SELENIUM] Testing: {app['name']}")

    # Navigate to URL
    driver.get(app['url'])
    driver.maximize_window()

    # Wait for page to load
    wait = WebDriverWait(driver, 10)
    wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
    time.sleep(2)  # Wait for dynamic content

    # Take full page screenshot
    # Include TEST_ID in the filename
    full_screenshot_path = full_screenshots_dir / f"test_{TEST_ID}_{app['name']}_full.png"
    driver.save_screenshot(str(full_screenshot_path))
    print(f"✅ Full screenshot saved: {full_screenshot_path}")

    # Take logo screenshot
    try:
        logo_element = driver.find_element(By.CSS_SELECTOR, app['logo_selector'])
        # Include TEST_ID in the filename
        logo_screenshot_path = logo_screenshots_dir / f"test_{TEST_ID}_{app['name']}_logo.png"
        logo_element.screenshot(str(logo_screenshot_path))

        # Assert the screenshot file exists and is not empty
        assert logo_screenshot_path.exists(), f"Logo screenshot not found: {logo_screenshot_path}"
        assert logo_screenshot_path.stat().st_size > 0, f"Logo screenshot is empty: {logo_screenshot_path}"

        print(f" Logo screenshot saved: {logo_screenshot_path}")

    except Exception as e:
        pytest.fail(f" Could not take logo screenshot for {app['name']}: {e}")