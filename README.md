# Operations Delay Analysis — Retail

End-to-end data cleaning, exploratory data analysis (EDA), and automated pipeline in Python (`pandas`, `NumPy`, `Matplotlib`, `Seaborn`) to identify where and why retail supply chain & delivery delays occur across 178k+ order records.

---

## Project Structure

```text
Operations Delay Analysis — Retail/
├── data/                   # Raw and cleaned datasets (gitignored)
│   └── raw/                # Kaggle DataCo dataset & held-out test slice
├── src/                    # Modular Python scripts
│   ├── map_schema.py       # Select 22 relevant operational & delay columns
│   ├── split_months.py     # Hold out latest month for automation testing
│   ├── inspect_data.py     # Diagnostic profiling (shape, nulls, duplicates, text)
│   └── clean_data.py       # Modular cleaning + derived features + cleaning log
├── notebooks/              # Interactive Jupyter notebooks (EDA & visuals)
├── outputs/                # Cleaning log, summary charts, and EDA report
│   └── cleaning_log.md
├── requirements.txt        # Python dependencies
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
3. **Run Day 1 pipeline scripts**
   ```powershell
   python src/map_schema.py
   python src/split_months.py
   python src/inspect_data.py
   python src/clean_data.py
   ```

---

## Current Progress
- **Day 1 (Completed):** Workspace setup, Kaggle DataCo schema mapping (`22` columns), month split (`178,396` main rows + held-out test month), data inspection, and modular cleaning (`178,396 × 27` cleaned dataset + `outputs/cleaning_log.md`).
- **Day 2 (Next):** Time-based & operational EDA, 4–6 summary charts, root-cause hypotheses, `run_pipeline()` automation test, and 1–2 page EDA summary.
