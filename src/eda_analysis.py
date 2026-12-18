from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

CLEANED_PATH = Path("data/cleaned_data.csv")
CHARTS_DIR = Path("outputs/charts")

WEEKDAY_ORDER = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday",
]


def compute_eda_summary(df: pd.DataFrame) -> dict:
    """Compute key time-based and operational delay metrics for reporting."""
    total_orders = len(df)
    late_orders = int(df["is_delayed"].sum())
    late_rate_pct = (late_orders / total_orders) * 100 if total_orders else 0.0
    avg_delay = float(df["delay_days"].mean())
    median_delay = float(df["delay_days"].median())

    by_hour = (
        df.groupby("order_hour", as_index=False)
        .agg(orders=("Order Id", "count"), late_rate=("is_delayed", "mean"), avg_delay=("delay_days", "mean"))
    )
    by_hour["late_rate_pct"] = by_hour["late_rate"] * 100

    by_weekday = (
        df.groupby("order_weekday", as_index=False)
        .agg(orders=("Order Id", "count"), late_rate=("is_delayed", "mean"), avg_delay=("delay_days", "mean"))
    )
    by_weekday["order_weekday"] = pd.Categorical(by_weekday["order_weekday"], categories=WEEKDAY_ORDER, ordered=True)
    by_weekday = by_weekday.sort_values("order_weekday")
    by_weekday["late_rate_pct"] = by_weekday["late_rate"] * 100

    by_month = (
        df.groupby("order_month", as_index=False)
        .agg(orders=("Order Id", "count"), late_rate=("is_delayed", "mean"), avg_delay=("delay_days", "mean"))
        .sort_values("order_month")
    )
    by_month["late_rate_pct"] = by_month["late_rate"] * 100

    by_shipping_mode = (
        df.groupby("Shipping Mode", as_index=False)
        .agg(orders=("Order Id", "count"), late_rate=("is_delayed", "mean"), avg_delay=("delay_days", "mean"))
        .sort_values("late_rate", ascending=False)
    )
    by_shipping_mode["late_rate_pct"] = by_shipping_mode["late_rate"] * 100

    by_region = (
        df.groupby("Order Region", as_index=False)
        .agg(orders=("Order Id", "count"), late_rate=("is_delayed", "mean"), avg_delay=("delay_days", "mean"))
        .sort_values("late_rate", ascending=False)
    )
    by_region["late_rate_pct"] = by_region["late_rate"] * 100

    by_category = (
        df.groupby("Category Name", as_index=False)
        .agg(orders=("Order Id", "count"), late_rate=("is_delayed", "mean"), avg_delay=("delay_days", "mean"))
        .query("orders >= 100")
        .sort_values("late_rate", ascending=False)
    )
    by_category["late_rate_pct"] = by_category["late_rate"] * 100

    return {
        "total_orders": total_orders,
        "late_orders": late_orders,
        "late_rate_pct": late_rate_pct,
        "avg_delay": avg_delay,
        "median_delay": median_delay,
        "by_hour": by_hour,
        "by_weekday": by_weekday,
        "by_month": by_month,
        "by_shipping_mode": by_shipping_mode,
        "by_region": by_region,
        "by_category": by_category,
    }


def generate_charts(df: pd.DataFrame, charts_dir: Path = CHARTS_DIR, summary: dict | None = None) -> list[Path]:
    """Generate and save 5 clean EDA summary charts."""
    charts_dir.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid", context="notebook")

    if summary is None:
        summary = compute_eda_summary(df)

    saved_paths: list[Path] = []

    # 1. Hourly Delay Rate
    fig, ax = plt.subplots(figsize=(9, 4.5))
    sns.lineplot(data=summary["by_hour"], x="order_hour", y="late_rate_pct", marker="o", linewidth=2.2, color="#1f77b4", ax=ax)
    ax.set_title("Late Delivery Rate (%) by Order Hour", fontsize=13, fontweight="bold")
    ax.set_xlabel("Order Hour of Day (0–23)")
    ax.set_ylabel("Late Delivery Rate (%)")
    ax.set_xticks(range(0, 24, 2))
    fig.tight_layout()
    p1 = charts_dir / "1_delay_by_hour.png"
    fig.savefig(p1, dpi=150)
    plt.close(fig)
    saved_paths.append(p1)

    # 2. Weekday Delay Rate
    fig, ax = plt.subplots(figsize=(9, 4.5))
    sns.barplot(data=summary["by_weekday"], x="order_weekday", y="late_rate_pct", color="#2ca02c", ax=ax)
    ax.set_title("Late Delivery Rate (%) by Day of Week", fontsize=13, fontweight="bold")
    ax.set_xlabel("Day of Week")
    ax.set_ylabel("Late Delivery Rate (%)")
    ax.tick_params(axis="x", rotation=20)
    fig.tight_layout()
    p2 = charts_dir / "2_delay_by_weekday.png"
    fig.savefig(p2, dpi=150)
    plt.close(fig)
    saved_paths.append(p2)

    # 3. Monthly Delay Rate Trend
    fig, ax = plt.subplots(figsize=(10, 4.5))
    sns.lineplot(data=summary["by_month"], x="order_month", y="late_rate_pct", marker="o", linewidth=2, color="#ff7f0e", ax=ax)
    ax.set_title("Monthly Late Delivery Rate (%) Trend", fontsize=13, fontweight="bold")
    ax.set_xlabel("Order Month")
    ax.set_ylabel("Late Delivery Rate (%)")
    step = max(1, len(summary["by_month"]) // 12)
    ax.set_xticks(range(0, len(summary["by_month"]), step))
    ax.tick_params(axis="x", rotation=45)
    fig.tight_layout()
    p3 = charts_dir / "3_delay_by_month.png"
    fig.savefig(p3, dpi=150)
    plt.close(fig)
    saved_paths.append(p3)

    # 4. Weekday x Hour Heatmap
    pivot = (
        df.pivot_table(index="order_weekday", columns="order_hour", values="is_delayed", aggfunc="mean")
        .reindex(WEEKDAY_ORDER)
        * 100
    )
    fig, ax = plt.subplots(figsize=(12, 5))
    sns.heatmap(pivot, cmap="YlOrRd", linewidths=0.3, cbar_kws={"label": "Late Rate (%)"}, ax=ax)
    ax.set_title("Late Delivery Rate (%) Heatmap: Weekday vs. Order Hour", fontsize=13, fontweight="bold")
    ax.set_xlabel("Order Hour of Day")
    ax.set_ylabel("Day of Week")
    fig.tight_layout()
    p4 = charts_dir / "4_weekday_hour_heatmap.png"
    fig.savefig(p4, dpi=150)
    plt.close(fig)
    saved_paths.append(p4)

    # 5. Shipping Mode & Top 10 Delayed Regions
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    sns.barplot(data=summary["by_shipping_mode"], x="late_rate_pct", y="Shipping Mode", color="#d62728", ax=axes[0])
    axes[0].set_title("Late Delivery Rate (%) by Shipping Mode", fontsize=12, fontweight="bold")
    axes[0].set_xlabel("Late Delivery Rate (%)")
    axes[0].set_ylabel("Shipping Mode")

    top_regions = summary["by_region"].head(10)
    sns.barplot(data=top_regions, x="late_rate_pct", y="Order Region", color="#9467bd", ax=axes[1])
    axes[1].set_title("Top 10 Regions by Late Delivery Rate (%)", fontsize=12, fontweight="bold")
    axes[1].set_xlabel("Late Delivery Rate (%)")
    axes[1].set_ylabel("Order Region")

    fig.tight_layout()
    p5 = charts_dir / "5_delay_by_shipping_mode_and_region.png"
    fig.savefig(p5, dpi=150)
    plt.close(fig)
    saved_paths.append(p5)

    return saved_paths


def print_eda_report(summary: dict) -> None:
    """Print key EDA findings to stdout."""
    print("=" * 60)
    print("EDA SUMMARY METRICS")
    print("=" * 60)
    print(f"Total Orders:      {summary['total_orders']:,}")
    print(f"Late Orders:       {summary['late_orders']:,} ({summary['late_rate_pct']:.2f}%)")
    print(f"Mean Delay (days): {summary['avg_delay']:.2f}")
    print(f"Median Delay:      {summary['median_delay']:.2f}")

    print("\n--- By Shipping Mode ---")
    print(summary["by_shipping_mode"][["Shipping Mode", "orders", "late_rate_pct", "avg_delay"]].to_string(index=False))

    print("\n--- Top 5 Delayed Regions ---")
    print(summary["by_region"].head(5)[["Order Region", "orders", "late_rate_pct", "avg_delay"]].to_string(index=False))

    print("\n--- Top 5 Delayed Categories (>=100 orders) ---")
    print(summary["by_category"].head(5)[["Category Name", "orders", "late_rate_pct", "avg_delay"]].to_string(index=False))


def run_eda(cleaned_path: Path = CLEANED_PATH, charts_dir: Path = CHARTS_DIR) -> dict:
    """Load cleaned CSV, compute EDA summary, print findings, and save charts."""
    df = pd.read_csv(cleaned_path)
    summary = compute_eda_summary(df)
    print_eda_report(summary)
    charts = generate_charts(df, charts_dir=charts_dir, summary=summary)
    print(f"\nSaved {len(charts)} charts to {charts_dir}/")
    return summary


if __name__ == "__main__":
    run_eda()
