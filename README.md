# Operations Delay Analysis — Retail

End-to-end data cleaning, exploratory data analysis (EDA), and automated pipeline in Python (`pandas`, `NumPy`, `Matplotlib`, `Seaborn`) to identify where and why retail supply chain & delivery delays occur across 178k+ order records.

---

## Project Structure

```text
Operations Delay Analysis — Retail/
├── data/                                   # Raw and cleaned datasets (gitignored)
│   └── raw/                                # Kaggle DataCo dataset & held-out test slice
├── src/                                    # Modular Python scripts
│   ├── map_schema.py                       # Select 22 relevant operational & delay columns
│   ├── split_months.py                     # Hold out latest month for automation testing
│   ├── inspect_data.py                     # Diagnostic profiling (shape, nulls, duplicates, text)
│   ├── clean_data.py                       # Modular cleaning + derived features + cleaning log
│   ├── eda_analysis.py                     # Time-based & operational EDA + 5 summary charts
│   └── run_pipeline.py                     # Single-entry-point automated pipeline
├── notebooks/
│   └── operations_delay_analysis.ipynb     # Interactive walkthrough & inline visuals
├── outputs/
│   ├── charts/                             # 5 EDA summary PNG charts
│   ├── cleaning_log.md                     # Cleaning audit log
│   └── EDA_Summary.md                      # 1-2 page EDA summary & hypotheses
├── requirements.txt                        # Python dependencies
├── .gitignore
├── LICENSE
└── README.md
```

---

## Setup & Usage

1. **Create & activate a virtual environment**
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```
2. **Install dependencies**
   ```powershell
   pip install -r requirements.txt
   ```
3. **Run the full automated pipeline on any monthly CSV in one step**
   ```powershell
   python src/run_pipeline.py data/raw/next_month_test.csv --output-dir outputs/next_month_test
   ```

---

## Progress & Key Results
- **Day 1 (Completed):** Workspace setup, Kaggle DataCo schema mapping (`22` columns), month split (`178,396` main rows + `2,123` held-out test rows), data inspection, and modular cleaning (`178,396 × 27` cleaned dataset + `outputs/cleaning_log.md`).
- **Day 2 (Completed):** Time-based & operational EDA (`57.26%` overall late rate, `0.57`-day mean delay), 5 summary charts in `outputs/charts/`, root-cause hypotheses in `outputs/EDA_Summary.md`, interactive notebook in `notebooks/operations_delay_analysis.ipynb`, and end-to-end `run_pipeline()` automation verified on `next_month_test.csv`.
