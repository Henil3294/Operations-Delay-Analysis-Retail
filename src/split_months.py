from pathlib import Path
import pandas as pd

INPUT_PATH = Path("data/mapped_data.csv")
MAIN_OUTPUT_PATH = Path("data/main_data.csv")
TEST_OUTPUT_PATH = Path("data/raw/next_month_test.csv")


def split_latest_month(
    input_path: Path = INPUT_PATH,
    main_output_path: Path = MAIN_OUTPUT_PATH,
    test_output_path: Path = TEST_OUTPUT_PATH,
):
    # 1. Load the mapped dataset
    df = pd.read_csv(input_path)
    print(f"Total rows in {input_path}: {len(df):,}")

    # 2. Parse dates into a temporary variable (don't overwrite the raw column yet)
    order_dates = pd.to_datetime(df["order date (DateOrders)"], errors="coerce")

    print(f"Unparseable dates: {order_dates.isna().sum():,}")
    print(f"Earliest order date: {order_dates.min()}")
    print(f"Latest order date:   {order_dates.max()}")

    # 3. Group by Year-Month (e.g., 2018-01) and inspect the last 6 months
    order_months = order_dates.dt.to_period("M")
    print("\nRow counts for the last 6 months:")
    print(order_months.value_counts().sort_index().tail(6))

    # 4. Identify the latest month and split using a boolean mask
    latest_month = order_months.max()
    is_latest_month = order_months == latest_month

    test_df = df[is_latest_month]      # Latest month only (for Step 9 automation test)
    main_df = df[~is_latest_month]     # All earlier months (for Cleaning & EDA)

    # 5. Save both files without index
    main_output_path.parent.mkdir(parents=True, exist_ok=True)
    test_output_path.parent.mkdir(parents=True, exist_ok=True)

    main_df.to_csv(main_output_path, index=False)
    test_df.to_csv(test_output_path, index=False)

    print(f"\nHeld out latest month ({latest_month}):")
    print(f"  Main dataset -> {main_output_path} ({len(main_df):,} rows)")
    print(f"  Test dataset -> {test_output_path} ({len(test_df):,} rows)")


if __name__ == "__main__":
    split_latest_month()