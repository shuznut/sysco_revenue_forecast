from config.columns import ENTITY_COLS
import holidays
import pandas as pd
from sklearn.preprocessing import LabelEncoder
import numpy as np
from utils.logger import logger
# from meteostat import Point, Daily
# from meteostat import Point
# from meteostat import Daily

def create_time_features(df):
    df["year"] = df["week"] // 100
    df["week_of_year"] = df["week"] % 100

    # Convert to date
    df["date"] = pd.to_datetime(
        df["year"].astype(str) + "-W" + df["week_of_year"].astype(str) + "-1",
        format="%G-W%V-%u"
    )
    df["month"] = df["date"].dt.month

    return df

def create_cyclical_time_features(df):
    df["week_sin"] = np.sin(2 * np.pi * df["week_of_year"] / 52)
    df["week_cos"] = np.cos(2 * np.pi * df["week_of_year"] / 52)
    return df

# creating lag features
def create_lag_features(df, cols, lags=[1,2,4,12]):
    for col in cols:
        for lag in lags:
            df[f"{col}_lag_{lag}"] = (
                df.groupby(ENTITY_COLS)[col]
                .shift(lag)
            )
    return df

# rolling mean
# def create_rolling_features(df, cols, windows=[4,8]):
#     for col in cols:
#         for w in windows:
#             df[f"{col}_roll_mean_{w}"] = (
#                 df.groupby(ENTITY_COLS)[col]
#                 .shift(1)
#                 .rolling(w)
#                 .mean()
#             )
#     return df

def create_rolling_features(df, cols, windows=[4,8]):

    for col in cols:
        for w in windows:

            df[f"{col}_roll_mean_{w}"] = (
                df.groupby(ENTITY_COLS)[col]
                .transform(lambda x: x.shift(1).rolling(w).mean())
            )

    return df

def create_trend_feature(df):
    df = df.sort_values(["city","cuisine","product_type","week"])
    df["time_index"] = (
        df.groupby(ENTITY_COLS)
        .cumcount()
    )
    return df

def create_revenue_momentum(df):
    df["revenue_momentum"] = (df["revenue_lag_1"] - df["revenue_lag_4"])

    return df

def create_holiday_feature(df):
    us_holidays = holidays.US()
    df["is_holiday_week"] = df["date"].apply(
        lambda x: 1 if x in us_holidays else 0
    )
    return df

def create_efficiency_features(df):
    df["cases_per_customer"] = df["cases"] / df["customer_count"]
    # df["revenue_per_case"] = df["revenue"] / df["cases"]
    return df

def encode_categorical_features(df, cols):
    encoders = {}
    for col in cols:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col])
        encoders[col] = le
    return df, encoders

# creating the features for master table
def build_feature_table(df, cols_for_lags):
    logger.info("Starting feature engineering")
    # Time features
    logger.info("Creating time features")
    df = create_time_features(df)

    # Seasonal cyclic encoding
    df = create_cyclical_time_features(df)

    # Trend
    df = create_trend_feature(df)

    # Holiday feature
    df = create_holiday_feature(df)

    # df = add_weather_features(df)

    # Efficiency features
    df = create_efficiency_features(df)

    # Lag features
    logger.info("Creating lag features")
    df = create_lag_features(df, cols_for_lags)

    # Momentum
    df = create_revenue_momentum(df)

    # Rolling features
    logger.info("Creating rolling features")
    df = create_rolling_features(df, cols_for_lags)

    # Remove rows created by lag NA
    df = df.dropna().reset_index(drop=True)

    # Encode categoricals
    logger.info("Encoding categorical variables")
    df, encoders = encode_categorical_features(df, ENTITY_COLS)
    logger.info("Feature engineering completed")

    return df, encoders

# def add_weather_features(df):

#     city_coords = {
#         "HOUSTON": (29.7604, -95.3698),
#         "SAN FRANCISCO": (37.7749, -122.4194),
#         "SPOKANE": (47.6588, -117.4260)
#     }

#     weather_frames = []

#     for city, (lat, lon) in city_coords.items():

#         location = Point(lat, lon)

#         start = df["date"].min()
#         end = df["date"].max()

#         weather = Daily(location, start, end)
#         weather = weather.fetch()

#         weather = weather.reset_index()

#         weather["city"] = city

#         weather = weather[["time", "city", "tavg", "rhum"]]

#         weather.rename(columns={
#             "time": "date",
#             "tavg": "temperature",
#             "rhum": "humidity"
#         }, inplace=True)

#         weather_frames.append(weather)

#     weather_df = pd.concat(weather_frames)

#     df = df.merge(weather_df, on=["city", "date"], how="left")

#     return df