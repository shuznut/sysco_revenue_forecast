# installing necessary libraries
import pandas as pd
from config.columns import SORT_COLS,cols_for_lags
from utils.logger import logger

# Loading the raw csv
def load_raw_data(path):
    try:
        df = pd.read_excel(path)
        logger.info("Raw data loaded successfully")
        return df

    except Exception as e:
        logger.error(f"Error loading raw data: {e}")
        raise

# removing the negative revenue row
def remove_negative_revenue(df):
    original_rows = len(df)
    df = df[df["revenue"] >= 0].copy()
    logger.info(
        f"Removed {original_rows - len(df)} rows with negative revenue"
    )
    return df

def sort_time_series(df):
    df = df.sort_values(SORT_COLS).reset_index(drop=True)
    logger.info("Time series sorted")
    return df