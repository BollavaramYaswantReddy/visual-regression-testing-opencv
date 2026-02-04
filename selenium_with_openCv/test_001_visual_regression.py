import cv2
import numpy as np
import pytest
from pathlib import Path
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from skimage.metrics import structural_similarity as ssim
from utility import load_test_data, OUTPUT_DIR,driver

# Config
TEST_ID = "001"
SSIM_THRESHOLD = 0.95


def capture_screenshot(driver, url: str, label: str) -> Path:
    driver.get(url)
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "body")))
    path = OUTPUT_DIR / f"test_{TEST_ID}_{label}.png"
    driver.save_screenshot(str(path))
    return path


def compare_images(baseline: Path, target: Path, labels: tuple[str, str], output: Path) -> float:
    b_img, t_img = cv2.imread(str(baseline)), cv2.imread(str(target))
    h, w = b_img.shape[:2]
    t_img = cv2.resize(t_img, (w, h))

    # SSIM + diff
    score, diff = ssim(cv2.cvtColor(b_img, cv2.COLOR_BGR2GRAY),
                       cv2.cvtColor(t_img, cv2.COLOR_BGR2GRAY),
                       full=True)
    diff = (diff * 255).astype("uint8")

    # Highlight differences
    mask = cv2.threshold(diff, 200, 255, cv2.THRESH_BINARY_INV)[1]
    for c in cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[0]:
        if cv2.contourArea(c) > 100:
            x, y, w_c, h_c = cv2.boundingRect(c)
            cv2.rectangle(t_img, (x, y), (x+w_c, y+h_c), (0, 0, 255), 2)

    # Add header + stack
    spacer = np.ones((h, 40, 3), dtype=np.uint8) * 255
    header = np.ones((80, w*2+40, 3), dtype=np.uint8) * 50
    font = cv2.FONT_HERSHEY_SIMPLEX

    cv2.putText(header, labels[0], (w//2-60, 50), font, 1.2, (0, 255, 0), 2)
    cv2.putText(header, labels[1], (w+40+w//2-60, 50), font, 1.2, (0, 0, 255), 2)

    final = np.vstack([header, np.hstack([b_img, spacer, t_img])])
    cv2.imwrite(str(output), final)
    return score


@pytest.mark.parametrize("env", [e for e in load_test_data() if e["name"] != "production"])
def test_001(driver, env):
    """
    Test ID: 001
    Visual Regression: Compare non-production envs against Production baseline.
    """

    data = load_test_data()
    prod = next((e for e in data if e["name"] == "production"), None)
    assert prod, " Production env missing in test_data.json"

    # Screenshots
    prod_ss = capture_screenshot(driver, prod["url"], "production")
    env_ss = capture_screenshot(driver, env["url"], env["name"])

    # Compare
    cmp_path = OUTPUT_DIR / f"test_{TEST_ID}_production_vs_{env['name']}.png"
    score = compare_images(prod_ss, env_ss, ("Production", env["name"].capitalize()), cmp_path)

    assert score > SSIM_THRESHOLD, (
        f" Regression: {env['name']} SSIM={score:.4f} (<{SSIM_THRESHOLD}). "
        f"See {cmp_path}"
    )
    print(f" {env['name']} passed with SSIM {score:.4f}")