"""Model training, evaluation, and operational summary."""
from __future__ import annotations
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

NUMERIC = ["distance_km", "prep_time_min", "courier_rating"]
CATEGORICAL = ["traffic_level", "weather"]

def analyze_orders(df: pd.DataFrame, test_size: float = 0.2, seed: int = 42,
                   z_threshold: float = 3.0) -> tuple[dict, pd.DataFrame]:
    if not 0 < test_size < 1:
        raise ValueError("test_size must be between 0 and 1.")
    X = df[NUMERIC + CATEGORICAL]
    y = df["delivery_time_min"]
    preprocessor = ColumnTransformer([
        ("numeric", StandardScaler(), NUMERIC),
        ("categorical", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL)
    ])
    model = Pipeline([("preprocessor", preprocessor), ("regressor", LinearRegression())])
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=seed
    )
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    residual_z = np.abs(stats.zscore(y.to_numpy(), nan_policy="omit"))
    anomalies = int(np.nansum(residual_z > z_threshold))
    metrics = {
        "records": int(len(df)),
        "train_records": int(len(X_train)),
        "test_records": int(len(X_test)),
        "mae_minutes": round(float(mean_absolute_error(y_test, predictions)), 3),
        "rmse_minutes": round(float(np.sqrt(mean_squared_error(y_test, predictions))), 3),
        "r2": round(float(r2_score(y_test, predictions)), 4),
        "delayed_orders": int((df["status"] == "delayed").sum()),
        "anomaly_count": anomalies
    }
    return metrics, df.groupby("status", as_index=False).agg(
        order_count=("order_id", "count"),
        average_delivery_min=("delivery_time_min", "mean")
    ).round(2)
