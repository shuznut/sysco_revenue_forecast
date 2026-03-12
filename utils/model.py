import numpy as np
import pandas as pd

from sklearn.metrics import mean_absolute_error, mean_squared_error
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from utils.logger import logger

from xgboost import XGBRegressor
from lightgbm import LGBMRegressor
from catboost import CatBoostRegressor


# -------------------------------
# Train-test split (time-based)
# -------------------------------
def time_based_split(df, target_col="revenue", test_size=0.2):

    # df = df.sort_values("week")
    df = df.sort_values(["city","cuisine","product_type","week"])

    split_index = int(len(df) * (1 - test_size))

    train_df = df.iloc[:split_index]
    test_df = df.iloc[split_index:]

    X_train = train_df.drop(columns=[target_col])
    y_train = train_df[target_col]

    X_test = test_df.drop(columns=[target_col])
    y_test = test_df[target_col]

    return X_train, X_test, y_train, y_test


# -------------------------------
# Evaluation metrics
# -------------------------------
def evaluate_model(y_true, y_pred):

    mae = mean_absolute_error(y_true, y_pred)

    rmse = np.sqrt(mean_squared_error(y_true, y_pred))

    mape = np.mean(np.abs((y_true - y_pred) / y_true)) * 100

    return {
        "MAE": mae,
        "RMSE": rmse,
        "MAPE": mape
    }


# -------------------------------
# Train models
# -------------------------------
def train_models(X_train, y_train):

    models = {}

    # Baseline
    models["LinearRegression"] = LinearRegression()

    # Random Forest
    models["RandomForest"] = RandomForestRegressor(
        n_estimators=200,
        max_depth=10,
        random_state=42
    )

    # XGBoost
    models["XGBoost"] = XGBRegressor(
        n_estimators=300,
        learning_rate=0.05,
        max_depth=6,
        random_state=42
    )

    # LightGBM
    models["LightGBM"] = LGBMRegressor(
        n_estimators=300,
        learning_rate=0.05,
        max_depth=6,
        random_state=42
    )

    # CatBoost
    models["CatBoost"] = CatBoostRegressor(
        iterations=300,
        learning_rate=0.05,
        depth=6,
        random_state=42,
        verbose=0
    )

    trained_models = {}
    for name, model in models.items():
        print(f"Training {name}...")
        logger.info(f"Training {name}")
        model.fit(X_train, y_train)
        trained_models[name] = model

    return trained_models


# -------------------------------
# Evaluate all models
# -------------------------------
def evaluate_models(models, X_test, y_test):
    results = []
    for name, model in models.items():
        preds = model.predict(X_test)
        metrics = evaluate_model(y_test, preds)
        metrics["Model"] = name
        results.append(metrics)
    results_df = pd.DataFrame(results)
    results_df = results_df.sort_values("MAPE")
    logger.info("Model evaluation completed")
    return results_df