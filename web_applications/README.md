# Web Applications

This folder contains three small web applications used for **visual regression testing** demonstrations.  
They are designed to run locally (via `launcher.py`) and simulate different scenarios.

## Applications

1. **App 1 – Production (Baseline)**  
   - Runs on: **http://localhost:3333/app1**  
   - Name: **Verve Labs Production**  
   - Purpose: The baseline version with the original logo and layout.  
   - Used as the **reference (golden copy)** for regression testing.

2. **App 2 – Staging (Major Changes)**  
   - Runs on: **http://localhost:3331/app3**  
   - Name: **Verve Labs Staging**  
   - Still uses Verve branding but with larger structural/layout differences.  
   - Represents a **bigger drift** from baseline for regression testing.

3. **App 3 – Development (Subtle Changes)**  
   - Runs on: **http://localhost:3332/app2**  
   - Name: **Flow Labs Development** (Verve rebranded as Flow Labs)  
   - Intentional changes:  
     - Logo updated (`prod-logo.png` → `dev-logo.png`, smaller size).  
     - Text updated to reflect **Flow Labs**.  
     - Minor UI tweaks: spacing, font size, padding.  




## Typical Usage

1. Start apps with:
   ```bash
   python launcher.py
