# Data Cleaning Log

- **Initial shape:** 178,396 rows x 22 columns
- **Duplicates removed:** 0 exact duplicate rows dropped.
- **Text standardized (`Department Name`):** 239 values trimmed/normalized.
- **Text standardized (`Category Name`):** 1,543 values trimmed/normalized.
- **Text standardized (`Product Name`):** 1,279 values trimmed/normalized.
- **Text standardized (`Order Region`):** 17,925 values trimmed/normalized.
- **Datetime parsed (`order date (DateOrders)`):** Converted to datetime (0 unparseable/NaT).
- **Datetime parsed (`shipping date (DateOrders)`):** Converted to datetime (0 unparseable/NaT).
- **Missing values:** 0 missing values found across all columns.
- **Impossible values (`Days for shipping (real)`):** 0 negative values clipped to 0.
- **Impossible values (`Days for shipment (scheduled)`):** 0 negative values clipped to 0.
- **Derived columns added:** `delay_days`, `is_delayed`, `order_hour`, `order_weekday`, `order_month`.
- **Final shape:** 178,396 rows x 27 columns
