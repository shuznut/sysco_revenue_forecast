from pathlib import Path

# Project root
BASE_DIR = Path(__file__).resolve().parent.parent

# Data paths
RAW_DATA_PATH = BASE_DIR / "data" / "raw" / "sysco_sales_data.xlsx"
PROCESSED_DATA_DIR = BASE_DIR / "data" / "processed"
PROCESSED_DATA_PATH = BASE_DIR / "data" / "processed" / "master_feature_table.parquet"


# Output paths
FIGURES_DIR = BASE_DIR / "outputs" / "figures"
MODELS_DIR = BASE_DIR / "outputs" / "models"