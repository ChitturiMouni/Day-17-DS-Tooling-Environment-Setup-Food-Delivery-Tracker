"""Synthetic food-delivery data generation and input validation."""
from __future__ import annotations
import numpy as np
import pandas as pd

REQUIRED_COLUMNS = {
    "order_id", "distance_km", "prep_time_min", "traffic_level",
    "weather", "courier_rating", "delivery_time_min", "status"
}

def generate_orders(n: int = 25_000, seed: int = 42) -> pd.DataFrame:
    if not isinstance(n, int) or n <= 0:
        raise ValueError("Record count must be a positive integer.")
    rng = np.random.default_rng(seed)
    distance = rng.uniform(0.5, 20.0, n).round(2)
    prep = rng.integers(5, 36, n)
    traffic = rng.choice(["low", "medium", "high"], n, p=[0.30, 0.45, 0.25])
    weather = rng.choice(["clear", "rain", "storm"], n, p=[0.70, 0.23, 0.07])
    traffic_delay = pd.Series(traffic).map({"low": 2, "medium": 7, "high": 14}).to_numpy()
    weather_delay = pd.Series(weather).map({"clear": 0, "rain": 5, "storm": 12}).to_numpy()
    noise = rng.normal(0, 4, n)
    delivery = np.maximum(8, 8 + distance * 2.2 + prep + traffic_delay + weather_delay + noise).round(1)
    rating = rng.uniform(3.0, 5.0, n).round(1)
    status = np.where(delivery > 60, "delayed", "delivered")
    return pd.DataFrame({
        "order_id": [f"FD{idx:06d}" for idx in range(1, n + 1)],
        "distance_km": distance,
        "prep_time_min": prep,
        "traffic_level": traffic,
        "weather": weather,
        "courier_rating": rating,
        "delivery_time_min": delivery,
        "status": status
    })

def validate_orders(df: pd.DataFrame) -> pd.DataFrame:
    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")
    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")
    if df.empty:
        raise ValueError("Input dataset is empty.")
    if df["order_id"].isna().any() or df["order_id"].duplicated().any():
        raise ValueError("order_id values must be present and unique.")
    numeric = ["distance_km", "prep_time_min", "courier_rating", "delivery_time_min"]
    if df[numeric].isna().any().any():
        raise ValueError("Numeric fields cannot contain missing values.")
    if (df[["distance_km", "prep_time_min", "delivery_time_min"]] < 0).any().any():
        raise ValueError("Distance and time values cannot be negative.")
    if not df["courier_rating"].between(0, 5).all():
        raise ValueError("courier_rating must be between 0 and 5.")
    allowed_traffic = {"low", "medium", "high"}
    allowed_weather = {"clear", "rain", "storm"}
    if not set(df["traffic_level"]).issubset(allowed_traffic):
        raise ValueError("traffic_level contains an unsupported value.")
    if not set(df["weather"]).issubset(allowed_weather):
        raise ValueError("weather contains an unsupported value.")
    return df.copy()
