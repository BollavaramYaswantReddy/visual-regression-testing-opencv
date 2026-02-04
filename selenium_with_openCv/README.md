# Selenium + OpenCV: Visual Regression Testing

This folder demonstrates how we are integrating **OpenCV with Selenium** to **increase automation test coverage and accuracy** in visual validation.  
The results of all executions will be stored under the **`outputresults`** folder.

---

## Why Use OpenCV with Selenium?
- **Increased coverage:** Handles visual validation scenarios that Selenium alone cannot cover.
- **Higher accuracy:** OpenCV enables pixel-to-pixel difference detection and structural similarity (SSIM) analysis.
- **Detects visual regressions:** Identifies changes in images, logos, layout, and color.
- **Objective results:** Automated pass/fail based on image similarity, not subjective human review.

---

## What OpenCV Adds
- **Pixel-to-pixel difference:** Detects even the smallest visual changes.
- **Structural Similarity Index (SSIM):** Measures overall layout and visual similarity.
- **Template matching:** Finds logos or elements even if their position changes.
- **Automated reporting:** Generates difference images and visual reports in `outputresults/`.

---

## Project Structure
```
selenium+opencv/
│── test_001_visual_regression.py 
│── test_002_fullpage_visual_regression.py 
│── test_003_logo_comparison.py 
│── utility.py 
│── requirements.txt 
│── README.md 
```




---

## Test Data Configuration
The **`test_data.json`** file defines environments and test parameters:
```json
[
  {
    "name": "production",
    "url": "http://localhost:3333/",
    "logo_selector": ".logo img",
    "mask_selectors": [".timestamp"]
  },
  {
    "name": "staging",
    "url": "http://localhost:3331/",
    "logo_selector": ".logo img",
    "mask_selectors": [".timestamp"]
  }
]
```


url: Application environment (production, staging, development, etc.)

logo_selector: CSS selector to locate the logo.

mask_selectors: Elements to ignore during comparison (e.g., dynamic timestamps).



## How to Run

### Install dependencies
```bash
pip install -r requirements.txt 
```

### Run individual tests
Use pytest (recommended):
```bash
pytest test_001_visual_regression.py

pytest test_002_fullpage_visual_regression.py

pytest test_003_logo_comparison.py
```

### Output
Results and difference images will be saved in the `outputresults/` folder.


## Example Results (Baseline vs Test vs Diff)

When a test runs, three types of images are generated for each scenario:

| Baseline                                            | Test Screenshot                        | Diff Result                                                |
|-----------------------------------------------------|----------------------------------------|------------------------------------------------------------|
| ![Baseline](output_results/test_001_production.png) | ![Test](output_results/test_001_staging.png) | ![Diff](output_results/test_001_production_vs_staging.png) |

- **Baseline:** The original "golden" screenshot captured from a stable version of the app.  
- **Test Screenshot:** The current run’s screenshot.  
- **Diff Result:** Highlights differences (in red/blue/green) between the baseline and test.  

✅ **Pass:** If no differences are detected (or only ignored elements differ).  
❌ **Fail:** If visual mismatches exceed the configured threshold.  
