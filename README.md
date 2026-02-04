# How Can We Find Differences in Two Images?

The problem of comparing two images is central to **visual regression testing**.  
We need to know not just if a page loads, but whether it **looks correct**.

![Diff](test_img.png) |

---

## Slide 1: Title Slide
**Title:** Visual Regression Testing: Enhancing Automation with OpenCV and Selenium  
**Subtitle:** Increasing Automation Test Coverage and Accuracy in Visual Validation  

---

## Slide 2: The Problem – The Limitations of Selenium Alone
**Main Point:** Standard Selenium tests are great for functional validation but fail at visual comparison.

- ✔️ Checks if elements like buttons and text are visible and present.  
- ❌ Does not detect changes in color, logo position, or layout.  
- ❌ Struggles with dynamic changes like timestamps or layout shifts.  
- ⚠️ Ultimately, it focuses on **functional validation**, not visual comparison.  

---

## Slide 3: The Solution – Why Use OpenCV with Selenium?
**Title:** The Power of Two: OpenCV + Selenium  
**Main Point:** Integrating OpenCV with Selenium drastically improves visual validation capabilities.

- **Increased Coverage:** Handles visual validation scenarios that Selenium alone cannot cover.  
- **Higher Accuracy:** Pixel-to-pixel difference detection and Structural Similarity (SSIM).  
- **Detects Visual Regressions:** Identifies changes in images, logos, layout, and color.  
- **Objective Results:** Automated pass/fail results based on image similarity.  

---

## Slide 4: How It Works – What OpenCV Adds
**Title:** The Technical Edge: OpenCV's Capabilities

- 🔎 **Pixel-to-pixel difference:** Detects even the smallest changes.  
- 📐 **Structural Similarity Index (SSIM):** Measures layout and visual similarity.  
- 🖼️ **Template Matching:** Finds logos or elements even if their position changes.  
- 📊 **Automated Reporting:** Generates difference images and visual reports.  

---

## Slide 5: A Practical Example
**Title:** Example – Spotting the Difference

| Baseline                                            | Test Screenshot                        | Diff Result                                                |
|-----------------------------------------------------|----------------------------------------|------------------------------------------------------------|
| ![Baseline](output_results/test_001_production.png) | ![Test](output_results/test_001_staging.png) | ![Diff](output_results/test_001_production_vs_staging.png) |


**Image Placeholder:**  

- The **left image** = Baseline (original stable state).  
- The **right image** = Test Screenshot (with a subtle changes).  
- The tool would detect the change → ❌ **Test Fails** (visual mismatch detected).  

---

## Slide 6: Understanding the Output
**Title:** The Three Images

When a test runs, three images are generated:

1. **Baseline:** The "golden" screenshot from a stable app version.  
2. **Test Screenshot:** The current run’s screenshot.  
3. **Diff Result:** Highlights differences between baseline and test.  

✅ **Pass:** No differences or only ignored elements.  
❌ **Fail:** Visual mismatches exceed the allowed threshold.  

---

## Slide 7: Project Structure and Setup
**Title:** Getting Started – A Look at the Project

**Apps for Demo:**
- **App 1 – Production (Baseline):** The reference version.  
- **App 2 – Staging (Small Changes):** Small differences from baseline.  
- **App 3 – Development (Subtle Changes):** Small UI tweaks & rebranded logo.
# IntegratingOpenCvWithSelenium
