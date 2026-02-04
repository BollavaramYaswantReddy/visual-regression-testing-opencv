import json
from pathlib import Path
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

ROOT_DIR = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT_DIR / "output_results"
DATA_FILE = ROOT_DIR / "test_data.json"


def load_test_data():
    return json.loads(DATA_FILE.read_text())


def reset_output_dir(test_id):
    """
    Deletes all files for a specific test ID within the output directory.
    This ensures that previous runs of the same test do not interfere with new results.
    """
    OUTPUT_DIR.mkdir(exist_ok=True, parents=True)
    for f in OUTPUT_DIR.glob(f"test_{test_id}*"):
        f.unlink()


def setup_test_output_directory():
    """
    Ensure OUTPUT_DIR exists. This function is now minimal as `reset_output_dir`
    handles the specific cleanup.
    """
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


@pytest.fixture(scope="module")
def driver(request):
    """
    Pytest fixture to provide a WebDriver instance.
    It identifies the test ID from the requesting test module to
    clean up the output directory before the test run.
    """
    test_id = request.module.TEST_ID
    opts = Options()
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    opts.add_argument("--disable-gpu")
    drv = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=opts)
    drv.maximize_window()
    reset_output_dir(test_id)
    yield drv
    drv.quit()