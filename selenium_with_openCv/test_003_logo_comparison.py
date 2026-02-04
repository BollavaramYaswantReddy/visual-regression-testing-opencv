import os, time, cv2
import numpy as np
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from skimage.metrics import structural_similarity as ssim
from utility import setup_test_output_directory, load_test_data, OUTPUT_DIR, driver

TEST_ID = "003"
SSIM_THRESHOLD = 0.98


def take_logo(driver, app):
    driver.get(app["url"]);
    driver.maximize_window()
    setup_test_output_directory()
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "body")))
    time.sleep(2)
    path = os.path.join(OUTPUT_DIR, f"test_{TEST_ID}_{app['name']}_logo.png")
    try:
        driver.find_element(By.CSS_SELECTOR, app["logo_selector"]).screenshot(path)
    except Exception as e:
        pytest.fail(f"Logo screenshot failed for {app['name']}: {e}")
    return path


def compare_logos(prod_path, other_path, other_name):
    imgA, imgB = cv2.imread(prod_path), cv2.imread(other_path)
    imgB = cv2.resize(imgB, (imgA.shape[1], imgA.shape[0]))
    score, diff = ssim(cv2.cvtColor(imgA, cv2.COLOR_BGR2GRAY),
                       cv2.cvtColor(imgB, cv2.COLOR_BGR2GRAY), full=True)
    diff_img = (diff * 255).astype("uint8")
    _, thresh = cv2.threshold(diff_img, 0, 255, cv2.THRESH_BINARY_INV | cv2.THRESH_OTSU)
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    for c in contours:
        if cv2.contourArea(c) > 50:
            x, y, w, h = cv2.boundingRect(c)
            cv2.rectangle(imgA, (x, y), (x + w, y + h), (0, 0, 255), 2)
            cv2.rectangle(imgB, (x, y), (x + w, y + h), (0, 0, 255), 2)

    # Add header + labels
    h, w = imgA.shape[:2]
    header = np.ones((80, w * 2, 3), dtype=np.uint8) * 50  # Adjusted width, no spacer
    font = cv2.FONT_HERSHEY_SIMPLEX

    # Use smaller font scale and adjust position
    cv2.putText(header, "Production", (w // 2 - 40, 50), font, 0.6, (0, 255, 0), 2)
    cv2.putText(header, other_name.capitalize(), (w + w // 2 - 60, 50), font, 0.6, (0, 0, 255), 2)

    final = np.vstack([header, np.hstack([imgA, imgB])])  # Removed spacer
    out_path = os.path.join(OUTPUT_DIR, f"test_{TEST_ID}_comparison_{other_name}.png")
    cv2.imwrite(out_path, final)

    return score, out_path


@pytest.mark.parametrize("app", load_test_data())
def test_take_logo_screenshots(driver, app):
    take_logo(driver, app)


@pytest.mark.parametrize("production_app", [a for a in load_test_data() if a["name"] == "production"])
@pytest.mark.parametrize("other_app", [a for a in load_test_data() if a["name"] != "production"])
def test_logo_comparison(production_app, other_app):
    prod_path = os.path.join(OUTPUT_DIR, f"test_{TEST_ID}_{production_app['name']}_logo.png")
    other_path = os.path.join(OUTPUT_DIR, f"test_{TEST_ID}_{other_app['name']}_logo.png")
    score, out_path = compare_logos(prod_path, other_path, other_app["name"])
    assert score > SSIM_THRESHOLD, f"Logo mismatch: {other_app['name']} vs Production (SSIM={score:.4f}) → {out_path}"