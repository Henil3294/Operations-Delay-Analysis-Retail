from pathlib import Path
import pandas as pd

INPUT_PATH = Path("data/main_data.csv")

TEXT_CHECK_COLS = [
    "Shipping Mode",
    "Delivery Status",
    "Category Name",
    "Market",
    "Order Region",
    "Order Status",
]

NUMERIC_FOCUS_COLS = [
    "Days for shipping (real)",
    "Days for shipment (scheduled)",
    "Order Item Quantity",
    "Sales",
    "Order Profit Per Order",
]


def inspect_data(input_path: Path = INPUT_PATH):
    df = pd.read_csv(input_path)

    # 1. Shape & Preview
    print("=" * 60)
    print("1. SHAPE & PREVIEW")
    print("=" * 60)
    print(f"Shape: {df.shape[0]:,} rows x {df.shape[1]} columns\n")
    print(df.head(5))

    # 2. Data Types
    print("\n" + "=" * 60)
    print("2. DATA TYPES (df.info)")
    print("=" * 60)
    df.info()

    # 3. Missing Values
    print("\n" + "=" * 60)
    print("3. MISSING VALUES")
    print("=" * 60)
    missing = df.isna().sum()
    missing_only = missing[missing > 0]
    if missing_only.empty:
        print("No missing values found in any column.")
    else:
        missing_pct = (missing_only / len(df) * 100).round(2)
        print(pd.DataFrame({"missing_count": missing_only, "missing_pct": missing_pct}))

    # 4. Duplicates
    print("\n" + "=" * 60)
    print("4. DUPLICATES")
    print("=" * 60)
    print(f"Exact duplicate rows:      {df.duplicated().sum():,}")
    print(f"Duplicate Order Item Ids:  {df['Order Item Id'].duplicated().sum():,}")

    # 5. Numeric Ranges & Anomalies
    print("\n" + "=" * 60)
    print("5. NUMERIC RANGES & ANOMALIES")
    print("=" * 60)
    print(df[NUMERIC_FOCUS_COLS].describe().round(2).T[["count", "mean", "min", "50%", "max"]])
    print("\nNegative value counts:")
    for col in NUMERIC_FOCUS_COLS:
        neg_count = (df[col] < 0).sum()
        print(f"  {col}: {neg_count:,}")

    # 6. Text Consistency
    print("\n" + "=" * 60)
    print("6. TEXT CONSISTENCY")
    print("=" * 60)
    for col in TEXT_CHECK_COLS:
        series = df[col].dropna().astype(str)
        has_spaces = (series != series.str.strip()).sum()
        case_variants = series.nunique() - series.str.strip().str.lower().nunique()

        print(f"\n--- {col} (unique={series.nunique()}, extra_spaces={has_spaces}, case_variants={case_variants}) ---")
        print(df[col].value_counts(dropna=False).head(15))


if __name__ == "__main__":
    inspect_data()