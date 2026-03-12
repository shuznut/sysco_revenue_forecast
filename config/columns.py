# Entity definition (time series key)
ENTITY_COLS = ["city", "cuisine", "product_type"]

# Time column
TIME_COL = "week"

# Target variable
TARGET_COL = "revenue"

# Numerical driver features
NUMERIC_FEATURES = ["customer_count", "cases"]

# Columns used for sorting
SORT_COLS = ENTITY_COLS + [TIME_COL]
cols_for_lags = [TARGET_COL] + NUMERIC_FEATURES
