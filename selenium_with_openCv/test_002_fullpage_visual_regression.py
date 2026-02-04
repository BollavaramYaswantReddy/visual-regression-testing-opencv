import os, time, json, cv2, pytest
import numpy as np
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from skimage.metrics import structural_similarity as ssim
from utility import load_test_data, OUTPUT_DIR,driver

# ---------------- CONFIG ----------------
TEST_ID = "002"
SSIM_THRESHOLD = 0.95


def mask_elements(driver, img, selectors):
    ratio = driver.execute_script("return window.devicePixelRatio") or 1
    for s in selectors:
        for el in driver.find_elements(By.CSS_SELECTOR, s):
            loc, size = el.location_once_scrolled_into_view, el.size
            x, y, w, h = [int(loc['x'] * ratio), int(loc['y'] * ratio),
                          int(size['width'] * ratio), int(size['height'] * ratio)]
            cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 0), -1)
    return img


def screenshot(driver, url, env, selectors):
    driver.get(url);
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "body")))
    time.sleep(2)
    img = cv2.imdecode(np.frombuffer(driver.get_screenshot_as_png(), np.uint8), 1)
    if selectors: img = mask_elements(driver, img, selectors)
    path = OUTPUT_DIR / f"test_{TEST_ID}_{env}_masked.png";
    cv2.imwrite(str(path), img)
    return img


def compare_and_save(prod, tgt, env):
    tgt_resized = cv2.resize(tgt, (prod.shape[1], prod.shape[0]))
    score, diff = ssim(cv2.cvtColor(prod, cv2.COLOR_BGR2GRAY),
                       cv2.cvtColor(tgt_resized, cv2.COLOR_BGR2GRAY), full=True)
    diff = (diff * 255).astype("uint8")
    _, thresh = cv2.threshold(diff, 200, 255, cv2.THRESH_BINARY_INV)
    for c in cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[0]:
        if cv2.contourArea(c) > 100:
            x, y, w, h = cv2.boundingRect(c);
            cv2.rectangle(tgt_resized, (x, y), (x + w, y + h), (0, 0, 255), 2)

    # Add header + labels
    h, w = prod.shape[:2]
    spacer = np.ones((h, 40, 3), dtype=np.uint8) * 255
    header = np.ones((80, w * 2 + 40, 3), dtype=np.uint8) * 50
    font = cv2.FONT_HERSHEY_SIMPLEX

    cv2.putText(header, "Production", (w // 2 - 60, 50), font, 1.2, (0, 255, 0), 2)
    cv2.putText(header, env.capitalize(), (w + 40 + w // 2 - 60, 50), font, 1.2, (0, 0, 255), 2)

    final = np.vstack([header, np.hstack([prod, spacer, tgt_resized])])
    out = OUTPUT_DIR / f"test_{TEST_ID}_fullpage_prod_vs_{env}.png"
    cv2.imwrite(str(out), final)

    return score, out


@pytest.mark.parametrize("env", [e for e in load_test_data() if e["name"] != "production"])
def test_visual_regression(driver, env):
    """Test ID: 002 - Production vs Env"""
    data = load_test_data()
    prod = next(e for e in data if e["name"] == "production")
    prod_img = screenshot(driver, prod["url"], "production", prod.get("mask_selectors", []))
    tgt_img = screenshot(driver, env["url"], env["name"], env.get("mask_selectors", []))
    score, out = compare_and_save(prod_img, tgt_img, env["name"])
    assert score > SSIM_THRESHOLD, f" Regression in {env['name']} (SSIM={score:.4f}) → {out}"
    print(f" Passed {env['name']} (SSIM={score:.4f}) → {out}")