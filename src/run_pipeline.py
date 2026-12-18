import argparse
from pathlib import Path
import pandas as pd

from clean_data import clean_dataframe
from eda_analysis import compute_eda_summary, generate_charts, print_eda_report


def load_csv_with_fallback(input_path: Path) -> pd.DataFrame:
    """Load CSV using utf-8 with latin1 fallback."""
    try:
        return pd.read_csv(input_path, encoding="utf-8")
    except UnicodeDecodeError:
        return pd.read_csv(input_path, encoding="latin1")


def run_pipeline(input_csv: str | Path, output_dir: str | Path = "outputs") -> dict:
    """
    Single-entry-point automated pipeline:
    1. Load raw/mapped CSV
    2. Clean data & generate cleaning log
    3. Export cleaned_data.csv & cleaning_log.md
    4. Run EDA metrics & save 5 summary charts
    """
    input_path = Path(input_csv)
    out_dir = Path(output_dir)
    charts_dir = out_dir / "charts"
    out_dir.mkdir(parents=True, exist_ok=True)
    charts_dir.mkdir(parents=True, exist_ok=True)

    print(f"Running pipeline on: {input_path}")
    raw_df = load_csv_with_fallback(input_path)

    cleaned_df, log_lines = clean_dataframe(raw_df)
    cleaned_csv_path = out_dir / "cleaned_data.csv"
    log_path = out_dir / "cleaning_log.md"

    cleaned_df.to_csv(cleaned_csv_path, index=False)
    log_path.write_text("\n".join(log_lines) + "\n", encoding="utf-8")

    summary = compute_eda_summary(cleaned_df)
    print_eda_report(summary)
    charts = generate_charts(cleaned_df, charts_dir=charts_dir, summary=summary)

    print(f"\nPipeline complete for {input_path.name}:")
    print(f"  - Cleaned CSV:  {cleaned_csv_path}")
    print(f"  - Cleaning Log: {log_path}")
    print(f"  - Charts Saved: {len(charts)} files in {charts_dir}")
    return summary


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run end-to-end Operations Delay Analysis pipeline.")
    parser.add_argument("input_csv", nargs="?", default="data/main_data.csv", help="Path to input CSV file")
    parser.add_argument("--output-dir", default="outputs", help="Directory for pipeline outputs")
    args = parser.parse_args()
    run_pipeline(args.input_csv, args.output_dir)
