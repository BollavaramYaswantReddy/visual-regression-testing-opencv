# Selenium Only Testing

This folder demonstrates **Selenium-only (semi-automation)** testing for web applications.

---

## How to Run

1. **Install dependencies:**
   
   Open a terminal, navigate to this folder, and run:
   ```bash
   pip install -r requirements.txt
   ```
2. **Run the tests:**

   Use pytest (recommended):
   
   ```bash
   pytest
   ```
   or
   ```bash
   pytest test_s01_visual_regression.py
   ```
   
## What This Does
- Checks if web application elements (buttons, text, images) are visible and present.

- Takes full-page screenshots and logo screenshots for record-keeping.

- Stores screenshots under the outputresults/ folder with unique test IDs.

- Does not detect color changes, logo position changes, or layout differences.

- Focuses on functional validation, not visual comparison.

- ⚠️ Will suffer to identify visual comparison and dynamic changes (e.g., timestamps, layout shifts).