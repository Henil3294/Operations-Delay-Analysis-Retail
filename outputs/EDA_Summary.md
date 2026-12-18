# Operations Delay Analysis — Retail: EDA Summary

**Dataset:** Kaggle DataCo Smart Supply Chain (`178,396` main orders; `2,123` held-out next-month test orders)  
**Scope:** Stage 1 — Data Cleaning, Exploratory Data Analysis & One-Step Pipeline Automation

---

## 1. Dataset & Cleaning Overview

- **Raw → Cleaned Shape:** `178,396 rows × 22 mapped columns` → `178,396 rows × 27 cleaned columns`
- **Cleaning Actions (`src/clean_data.py`):**
  - **Text Standardization:** Trimmed and normalized internal whitespace across `Order Region` (`17,925` rows), `Category Name` (`1,543` rows), `Product Name` (`1,279` rows), and `Department Name` (`239` rows).
  - **Datetime Parsing:** Converted `order date (DateOrders)` and `shipping date (DateOrders)` to `datetime` (`0` unparseable).
  - **Quality Guards:** Verified `0` duplicates, `0` missing values, and `0` negative shipping days (with automated median/`"Unknown"` imputation and clipping in place for future files).
  - **Derived Features:** Added `delay_days`, `is_delayed`, `order_hour`, `order_weekday`, and `order_month`.

---

## 2. Key Findings

- **Overall Delay Rate:** **57.26%** of orders (`102,154` of `178,396`) arrived late, with a **mean delay of 0.57 days** and **median delay of 1.00 day**.
- **Shipping Mode Disparity (Strongest Driver):**
  - **First Class:** **100.00% late** (avg delay **1.00 day**)
  - **Second Class:** **79.72% late** (avg delay **1.99 days** — highest severity)
  - **Same Day:** **47.86% late** (avg delay **0.48 days**)
  - **Standard Class:** **39.75% late** (avg delay **-0.004 days** — most reliable)
- **Regional Hotspots:** Highest late rates occur in **Central Africa (60.70%)**, **South Asia (58.64%)**, **Western Europe (58.52%)**, **South of USA (58.10%)**, and **East of USA (57.98%)**.
- **Category Hotspots (≥100 orders):** **Pet Supplies (63.41%)**, **Lacrosse (62.10%)**, **Cameras (61.99%)**, **Toys (61.66%)**, and **Music (60.69%)**.

---

## 3. Root-Cause Hypotheses

1. **Unrealistic SLA Promises on Expedited Tiers:** *First Class (100% late, 1.00-day avg delay) and Second Class (79.72% late, 1.99-day avg delay) consistently miss targets because scheduled transit windows are tighter than actual fulfillment/carrier capacity.*
2. **Long-Haul & Customs Bottlenecks in High-Delay Regions:** *Regions like Central Africa (60.70%) and South Asia (58.64%) experience elevated late rates likely due to longer transit distances, regional carrier handoffs, or customs clearance.*
3. **Standard Class Buffers Absorb Variability:** *Standard Class achieves the lowest late rate (39.75%, -0.004-day avg delay) because its scheduled window includes realistic buffer time.*

---

## 4. Visual Summary (`outputs/charts/`)

1. `1_delay_by_hour.png` — Hourly late delivery rate trend across 24 hours.
2. `2_delay_by_weekday.png` — Late delivery rate comparison across days of the week.
3. `3_delay_by_month.png` — Monthly late delivery rate trend over time.
4. `4_weekday_hour_heatmap.png` — Weekday × Order Hour late delivery rate heatmap.
5. `5_delay_by_shipping_mode_and_region.png` — Late delivery rate by Shipping Mode and Top 10 Order Regions.

---

## 5. One-Step Automation Verification

- **Entry Point:** `python src/run_pipeline.py <input_csv> --output-dir <dir>`
- **Validation:** Tested end-to-end on the held-out `data/raw/next_month_test.csv` (`2,123` orders), automatically producing `cleaned_data.csv`, `cleaning_log.md`, and all 5 updated charts (`58.69%` late rate, `0.61` mean delay) with zero manual edits.
