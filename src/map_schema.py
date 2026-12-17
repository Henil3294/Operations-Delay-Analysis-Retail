from pathlib import Path
import pandas as pd

INPUT_PATH = Path("data/raw/DataCoSupplyChainDataset.csv")
OUTPUT_PATH = Path("data/mapped_data.csv")

KEEP_COLUMNS = [
    # Core Delay & Timing
    "order date (DateOrders)",
    "shipping date (DateOrders)",
    "Days for shipping (real)",
    "Days for shipment (scheduled)",
    "Delivery Status",
    "Late_delivery_risk",
    # Operational & Location Dimensions
    "Shipping Mode",
    "Department Name",
    "Category Name",
    "Product Name",
    "Market",
    "Order Region",
    "Order Country",
    "Order City",
    "Order Status",
    "Customer Segment",
    "Type",
    # Order & Financial Context
    "Order Id",
    "Order Item Id",
    "Order Item Quantity",
    "Sales",
    "Order Profit Per Order",
]


def map_schema(input_path: Path = INPUT_PATH, output_path: Path = OUTPUT_PATH) -> pd.DataFrame:
    # 1. Load raw CSV (fall back to latin1 if utf-8 fails)
    try:
        df = pd.read_csv(input_path, encoding="utf-8")
        print("Loaded with encoding: utf-8")
    except UnicodeDecodeError:
        df = pd.read_csv(input_path, encoding="latin1")
        print("Loaded with encoding: latin1")

    # 2. Verify all requested columns exist before selecting
    missing_cols = [col for col in KEEP_COLUMNS if col not in df.columns]
    if missing_cols:
        raise ValueError(f"Missing expected columns in raw file: {missing_cols}")

    # 3. Select only the mapped columns (no cleaning yet)
    mapped_df = df[KEEP_COLUMNS]

    # 4. Save without index
    output_path.parent.mkdir(parents=True, exist_ok=True)
    mapped_df.to_csv(output_path, index=False)

    # 5. Print confirmation
    print(f"\nSaved: {output_path}")
    print(f"Shape: {mapped_df.shape[0]:,} rows x {mapped_df.shape[1]} columns\n")
    print("Columns:")
    for idx, col in enumerate(mapped_df.columns, start=1):
        print(f"  {idx:2d}. {col}")

    return mapped_df


if __name__ == "__main__":
    map_schema()