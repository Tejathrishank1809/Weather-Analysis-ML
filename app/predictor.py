import os
import joblib
import numpy as np
import pandas as pd


# ============================================================
# PROJECT PATHS
# ============================================================

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

PROJECT_DIR = os.path.dirname(
    BASE_DIR
)

MODEL_DIR = os.path.join(
    PROJECT_DIR,
    "models"
)


MODEL_PATH = os.path.join(
    MODEL_DIR,
    "random_forest_weather_model.pkl"
)

FEATURE_PATH = os.path.join(
    MODEL_DIR,
    "feature_columns.pkl"
)

METADATA_PATH = os.path.join(
    MODEL_DIR,
    "model_metadata.pkl"
)


# ============================================================
# LOAD MODEL
# ============================================================

def load_model():

    if not os.path.exists(MODEL_PATH):

        raise FileNotFoundError(
            f"Model file not found:\n{MODEL_PATH}"
        )

    if not os.path.exists(FEATURE_PATH):

        raise FileNotFoundError(
            f"Feature file not found:\n{FEATURE_PATH}"
        )


    model = joblib.load(
        MODEL_PATH
    )


    feature_columns = joblib.load(
        FEATURE_PATH
    )


    metadata = None


    if os.path.exists(
        METADATA_PATH
    ):

        metadata = joblib.load(
            METADATA_PATH
        )


    return (
        model,
        feature_columns,
        metadata
    )


# ============================================================
# FEATURE ENGINEERING
# ============================================================

def create_prediction_features(
    historical_df
):

    df = historical_df.copy()


    # --------------------------------------------------------
    # Make sure time is datetime
    # --------------------------------------------------------

    df["time"] = pd.to_datetime(
        df["time"]
    )


    # Sort chronologically

    df = df.sort_values(
        "time"
    ).reset_index(
        drop=True
    )


    # --------------------------------------------------------
    # TIME FEATURES
    # --------------------------------------------------------

    df["year"] = (
        df["time"].dt.year
    )

    df["month"] = (
        df["time"].dt.month
    )

    df["day"] = (
        df["time"].dt.day
    )

    df["hour"] = (
        df["time"].dt.hour
    )

    df["day_of_week"] = (
        df["time"].dt.dayofweek
    )


    # --------------------------------------------------------
    # CYCLICAL HOUR FEATURES
    # --------------------------------------------------------

    df["hour_sin"] = np.sin(
        2 * np.pi * df["hour"] / 24
    )

    df["hour_cos"] = np.cos(
        2 * np.pi * df["hour"] / 24
    )


    # --------------------------------------------------------
    # CYCLICAL MONTH FEATURES
    # --------------------------------------------------------

    df["month_sin"] = np.sin(
        2 * np.pi * df["month"] / 12
    )

    df["month_cos"] = np.cos(
        2 * np.pi * df["month"] / 12
    )


    # --------------------------------------------------------
    # TEMPERATURE LAG FEATURES
    # --------------------------------------------------------

    df["temperature_lag_1"] = (
        df["temperature"].shift(1)
    )

    df["temperature_lag_3"] = (
        df["temperature"].shift(3)
    )

    df["temperature_lag_6"] = (
        df["temperature"].shift(6)
    )

    df["temperature_lag_24"] = (
        df["temperature"].shift(24)
    )


    # --------------------------------------------------------
    # TEMPERATURE ROLLING FEATURES
    # --------------------------------------------------------

    df["temperature_rolling_3"] = (
        df["temperature"]
        .rolling(3)
        .mean()
    )

    df["temperature_rolling_6"] = (
        df["temperature"]
        .rolling(6)
        .mean()
    )

    df["temperature_rolling_24"] = (
        df["temperature"]
        .rolling(24)
        .mean()
    )


    # --------------------------------------------------------
    # OTHER WEATHER LAGS
    # --------------------------------------------------------

    if "humidity" in df.columns:

        df["humidity_lag_1"] = (
            df["humidity"].shift(1)
        )


    if "pressure" in df.columns:

        df["pressure_lag_1"] = (
            df["pressure"].shift(1)
        )


    if "wind_speed" in df.columns:

        df["wind_speed_lag_1"] = (
            df["wind_speed"].shift(1)
        )


    return df


# ============================================================
# CREATE NEXT-HOUR FEATURES
# ============================================================

def prepare_next_hour_features(
    historical_df,
    feature_columns
):

    df = create_prediction_features(
        historical_df
    )


    # --------------------------------------------------------
    # Create one future row
    # --------------------------------------------------------

    future_time = (
        df["time"].iloc[-1]
        + pd.Timedelta(hours=1)
    )


    future_row = {}


    # --------------------------------------------------------
    # Latest weather values
    # --------------------------------------------------------

    latest = df.iloc[-1]


    weather_columns = [
        "temperature",
        "humidity",
        "precipitation",
        "pressure",
        "wind_speed",
        "cloud_cover",
        "visibility"
    ]


    for column in weather_columns:

        if column in df.columns:

            future_row[column] = (
                latest[column]
            )


    # --------------------------------------------------------
    # Future time
    # --------------------------------------------------------

    future_row["time"] = future_time


    future_df = pd.DataFrame(
        [future_row]
    )


    # Combine history and future

    combined = pd.concat(
        [
            df,
            future_df
        ],
        ignore_index=True
    )


    # --------------------------------------------------------
    # Generate time features
    # --------------------------------------------------------

    combined["year"] = (
        combined["time"].dt.year
    )

    combined["month"] = (
        combined["time"].dt.month
    )

    combined["day"] = (
        combined["time"].dt.day
    )

    combined["hour"] = (
        combined["time"].dt.hour
    )

    combined["day_of_week"] = (
        combined["time"].dt.dayofweek
    )


    # --------------------------------------------------------
    # Cyclical features
    # --------------------------------------------------------

    combined["hour_sin"] = np.sin(
        2 * np.pi * combined["hour"] / 24
    )

    combined["hour_cos"] = np.cos(
        2 * np.pi * combined["hour"] / 24
    )

    combined["month_sin"] = np.sin(
        2 * np.pi * combined["month"] / 12
    )

    combined["month_cos"] = np.cos(
        2 * np.pi * combined["month"] / 12
    )


    # --------------------------------------------------------
    # Temperature lag features
    # --------------------------------------------------------

    combined["temperature_lag_1"] = (
        combined["temperature"].shift(1)
    )

    combined["temperature_lag_3"] = (
        combined["temperature"].shift(3)
    )

    combined["temperature_lag_6"] = (
        combined["temperature"].shift(6)
    )

    combined["temperature_lag_24"] = (
        combined["temperature"].shift(24)
    )


    # --------------------------------------------------------
    # Rolling features
    # --------------------------------------------------------

    combined["temperature_rolling_3"] = (
        combined["temperature"]
        .rolling(3)
        .mean()
    )

    combined["temperature_rolling_6"] = (
        combined["temperature"]
        .rolling(6)
        .mean()
    )

    combined["temperature_rolling_24"] = (
        combined["temperature"]
        .rolling(24)
        .mean()
    )


    # --------------------------------------------------------
    # Other lag features
    # --------------------------------------------------------

    if "humidity" in combined.columns:

        combined["humidity_lag_1"] = (
            combined["humidity"].shift(1)
        )


    if "pressure" in combined.columns:

        combined["pressure_lag_1"] = (
            combined["pressure"].shift(1)
        )


    if "wind_speed" in combined.columns:

        combined["wind_speed_lag_1"] = (
            combined["wind_speed"].shift(1)
        )


    # --------------------------------------------------------
    # Select future row
    # --------------------------------------------------------

    future_features = (
        combined.iloc[-1:]
        .copy()
    )


    # --------------------------------------------------------
    # Select exact training features
    # --------------------------------------------------------

    missing_features = [
        feature
        for feature in feature_columns
        if feature not in future_features.columns
    ]


    if missing_features:

        raise ValueError(
            "Missing model features: "
            + str(missing_features)
        )


    future_features = (
        future_features[
            feature_columns
        ]
    )


    # --------------------------------------------------------
    # Fill missing values
    # --------------------------------------------------------

    future_features = (
        future_features
        .replace(
            [np.inf, -np.inf],
            np.nan
        )
        .ffill()
        .bfill()
    )


    return future_features


# ============================================================
# PREDICT NEXT HOUR
# ============================================================

def predict_next_hour(
    historical_df
):

    model, feature_columns, metadata = (
        load_model()
    )


    future_features = (
        prepare_next_hour_features(
            historical_df,
            feature_columns
        )
    )


    prediction = model.predict(
        future_features
    )


    return float(
        prediction[0]
    )


# ============================================================
# FEATURE IMPORTANCE
# ============================================================

def get_feature_importance():

    model, feature_columns, metadata = (
        load_model()
    )


    # Check whether model supports
    # feature_importances_

    if not hasattr(
        model,
        "feature_importances_"
    ):

        raise ValueError(
            "The loaded model does not support "
            "feature importance."
        )


    importance = (
        model.feature_importances_
    )


    # Safety check

    if len(importance) != len(
        feature_columns
    ):

        raise ValueError(
            "Number of feature importance values "
            "does not match the number of model "
            "features."
        )


    importance_df = pd.DataFrame(
        {
            "feature": feature_columns,
            "importance": importance
        }
    )


    importance_df = (
        importance_df
        .sort_values(
            by="importance",
            ascending=False
        )
        .reset_index(
            drop=True
        )
    )


    return importance_df


# ============================================================
# MODEL INFORMATION
# ============================================================

def get_model_information():

    model, feature_columns, metadata = (
        load_model()
    )


    return {
        "model": model,
        "features": feature_columns,
        "metadata": metadata
    }