import json
from pathlib import Path
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

# Define root and output directories using pathlib for modern path handling
ROOT_DIR = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT_DIR / "output_results"
DATA_FILE = ROOT_DIR / "test_data.json"



def get_test_data():
    """Reads test data from JSON file."""
    return json.loads(DATA_FILE.read_text())


@pytest.fixture(scope='session')
def driver():
    """Setup Chrome driver and create output directories."""
    chrome_options = Options()
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    # Ensure the main output directory exists
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    service = Service(ChromeDriverManager().install())
    _driver = webdriver.Chrome(service=service, options=chrome_options)

    yield _driver
    _driver.quit()