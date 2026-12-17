from pathlib import Path
import pandas as pd

INPUT_PATH = Path("data/main_data.csv")
OUTPUT_PATH = Path("data/cleaned_data.csv")
LOG_PATH = Path("outputs/cleaning_log.md")

DATE_COLUMNS = ["order date (DateOrders)", "shipping date (DateOrders)"]
NON_NEGATIVE_COLUMNS = ["Days for shipping (real)", "Days for shipment (scheduled)"]


def remove_duplicates(df: pd.DataFrame, log: list[str]) -> pd.DataFrame:
    """Remove exact duplicate rows and log the count."""
    before = len(df)
    df = df.drop_duplicates().copy()
    removed = before - len(df)
    log.append(f"- **Duplicates removed:** {removed:,} exact duplicate rows dropped.")
    return df


def standardize_text(df: pd.DataFrame, log: list[str]) -> pd.DataFrame:
    """Trim leading/trailing spaces and collapse multiple internal spaces in text columns."""
    text_cols = [
        col for col in df.select_dtypes(include=["object", "string"]).columns
        if col not in DATE_COLUMNS
    ]
    total_fixed = 0
    for col in text_cols:
        cleaned = df[col].astype("string").str.replace(r"\s+", " ", regex=True).str.strip()
        changed = int((cleaned != df[col].astype("string")).sum())
        if changed > 0:
            total_fixed += changed
            log.append(f"- **Text standardized (`{col}`):** {changed:,} values trimmed/normalized.")
        df[col] = cleaned

    if total_fixed == 0:
        log.append("- **Text standardized:** No whitespace issues found.")
    return df


def parse_dates(df: pd.DataFrame, log: list[str]) -> pd.DataFrame:
    """Convert date columns from strings to datetime objects."""
    for col in DATE_COLUMNS:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")
            nat_count = int(df[col].isna().sum())
            log.append(f"- **Datetime parsed (`{col}`):** Converted to datetime ({nat_count:,} unparseable/NaT).")
    return df


def handle_missing_values(df: pd.DataFrame, log: list[str]) -> pd.DataFrame:
    """Impute numeric columns with median and text/categorical columns with 'Unknown'."""
    imputed_any = False
    for col in df.columns:
        null_count = int(df[col].isna().sum())
        if null_count == 0:
            continue
        imputed_any = True
        if pd.api.types.is_numeric_dtype(df[col]):
            median_val = df[col].median()
            df[col] = df[col].fillna(median_val)
            log.append(f"- **Missing numeric (`{col}`):** Filled {null_count:,} nulls with median ({median_val}).")
        elif pd.api.types.is_datetime64_any_dtype(df[col]):
            df = df.dropna(subset=[col])
            log.append(f"- **Missing datetime (`{col}`):** Dropped {null_count:,} rows with unparseable dates.")
        else:
            df[col] = df[col].fillna("Unknown")
            log.append(f"- **Missing categorical (`{col}`):** Filled {null_count:,} nulls with `'Unknown'`.")

    if not imputed_any:
        log.append("- **Missing values:** 0 missing values found across all columns.")
    return df


def handle_impossible_values(df: pd.DataFrame, log: list[str]) -> pd.DataFrame:
    """Clip negative shipping days to 0 if any appear."""
    for col in NON_NEGATIVE_COLUMNS:
        if col in df.columns:
            neg_count = int((df[col] < 0).sum())
            if neg_count > 0:
                df[col] = df[col].clip(lower=0)
            log.append(f"- **Impossible values (`{col}`):** {neg_count:,} negative values clipped to 0.")
    return df


def add_derived_columns(df: pd.DataFrame, log: list[str]) -> pd.DataFrame:
    """Create delay_days, is_delayed, order_hour, order_weekday, and order_month."""
    df["delay_days"] = df["Days for shipping (real)"] - df["Days for shipment (scheduled)"]
    df["is_delayed"] = (df["delay_days"] > 0).astype(int)
    df["order_hour"] = df["order date (DateOrders)"].dt.hour
    df["order_weekday"] = df["order date (DateOrders)"].dt.day_name()
    df["order_month"] = df["order date (DateOrders)"].dt.to_period("M").astype(str)
    log.append(
        "- **Derived columns added:** `delay_days`, `is_delayed`, `order_hour`, `order_weekday`, `order_month`."
    )
    return df


def clean_dataframe(df: pd.DataFrame) -> tuple[pd.DataFrame, list[str]]:
    """Run all cleaning steps on a DataFrame and return (cleaned_df, log_lines)."""
    log: list[str] = [
        "# Data Cleaning Log",
        "",
        f"- **Initial shape:** {df.shape[0]:,} rows x {df.shape[1]} columns",
    ]
    df = remove_duplicates(df, log)
    df = standardize_text(df, log)
    df = parse_dates(df, log)
    df = handle_missing_values(df, log)
    df = handle_impossible_values(df, log)
    df = add_derived_columns(df, log)
    log.append(f"- **Final shape:** {df.shape[0]:,} rows x {df.shape[1]} columns")
    return df, log


def clean_pipeline(
    input_path: Path = INPUT_PATH,
    output_path: Path = OUTPUT_PATH,
    log_path: Path = LOG_PATH,
) -> pd.DataFrame:
    """Load raw/mapped CSV, clean it, save cleaned CSV and cleaning log."""
    df = pd.read_csv(input_path)
    cleaned_df, log = clean_dataframe(df)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    log_path.parent.mkdir(parents=True, exist_ok=True)

    cleaned_df.to_csv(output_path, index=False)
    log_path.write_text("\n".join(log) + "\n", encoding="utf-8")

    print("\n".join(log))
    print(f"\nSaved cleaned dataset -> {output_path}")
    print(f"Saved cleaning log    -> {log_path}")
    return cleaned_df


if __name__ == "__main__":
    clean_pipeline()
