import base64
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

from weather_api import (
    geocode_city,
    get_current_weather,
    get_historical_weather
)

from predictor import (
    predict_next_hour,
    get_feature_importance
)


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Weather Intelligence ML",
    page_icon="🌦️",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ============================================================
# PROJECT PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent

PROJECT_DIR = BASE_DIR.parent

MODEL_DIR = PROJECT_DIR / "models"

RESULTS_DIR = PROJECT_DIR / "results"

BACKGROUND = (
    BASE_DIR
    / "assets"
    / "weather_bg.png"
)


# ============================================================
# LOAD MODEL METADATA
# ============================================================

MODEL_METADATA_PATH = (
    MODEL_DIR
    / "model_metadata.pkl"
)

if MODEL_METADATA_PATH.exists():

    model_metadata = joblib.load(
        MODEL_METADATA_PATH
    )

else:

    model_metadata = {
        "model_name":
            "Random Forest Regressor",

        "task":
            "Next-hour temperature prediction",

        "mae":
            0.352906,

        "rmse":
            0.564862,

        "r2":
            0.972584,

        "n_features":
            20
    }


# ============================================================
# LOAD MODEL COMPARISON
# ============================================================

MODEL_COMPARISON_PATH = (
    RESULTS_DIR
    / "model_comparison.csv"
)

if MODEL_COMPARISON_PATH.exists():

    model_comparison = pd.read_csv(
        MODEL_COMPARISON_PATH
    )

else:

    model_comparison = pd.DataFrame({
        "Model": [
            "Random Forest",
            "Gradient Boosting",
            "Linear Regression"
        ],

        "MAE": [
            0.352906,
            0.386222,
            0.414057
        ],

        "RMSE": [
            0.564862,
            0.591548,
            0.619116
        ],

        "R2": [
            0.972584,
            0.969933,
            0.967065
        ]
    })


# ============================================================
# BACKGROUND IMAGE
# ============================================================

if BACKGROUND.exists():

    image_data = base64.b64encode(
        BACKGROUND.read_bytes()
    ).decode()

else:

    image_data = ""


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(
    f"""
<style>

html, body, [class*="css"] {{

    font-family:
        Inter,
        -apple-system,
        BlinkMacSystemFont,
        "Segoe UI",
        sans-serif;
}}


.stApp {{

    background-image:

        linear-gradient(
            rgba(3, 12, 35, 0.78),
            rgba(3, 12, 35, 0.94)
        ),

        url(
            "data:image/png;base64,{image_data}"
        );

    background-size: cover;

    background-position: center;

    background-attachment: fixed;

    color: white;
}}


.block-container {{

    max-width: 1450px;

    padding-top: 2rem;

    padding-bottom: 3rem;
}}


#MainMenu {{
    visibility: hidden;
}}


footer {{
    visibility: hidden;
}}


header {{
    visibility: hidden;
}}


.stTextInput input {{

    background:
        rgba(10, 25, 55, 0.90)
        !important;

    color: white
        !important;

    border:
        1px solid
        rgba(150, 190, 255, 0.35)
        !important;

    border-radius: 14px
        !important;

    height: 48px;
}}


.stButton button {{

    height: 48px;

    border-radius: 14px;

    border:
        1px solid
        rgba(130, 200, 255, 0.35);

    background:
        linear-gradient(
            90deg,
            #159bd7,
            #6654e8
        );

    color: white;

    font-weight: 700;

    font-size: 15px;
}}


div[data-testid="stMetric"] {{

    background:
        rgba(10, 32, 70, 0.82);

    border:
        1px solid
        rgba(130, 180, 255, 0.20);

    border-radius: 16px;

    padding: 15px;
}}


div[data-testid="stMetricLabel"] {{
    color: #afc3e2 !important;
}}


div[data-testid="stMetricValue"] {{
    color: white !important;
}}


</style>
""",
    unsafe_allow_html=True
)


# ============================================================
# SESSION STATE
# ============================================================

if "location" not in st.session_state:

    st.session_state.location = None


if "weather" not in st.session_state:

    st.session_state.weather = None


if "historical_df" not in st.session_state:

    st.session_state.historical_df = None


if "prediction" not in st.session_state:

    st.session_state.prediction = None


# ============================================================
# HEADER
# ============================================================

st.html(
    """
    <div style="
        padding: 10px 0 18px 0;
    ">

        <div style="
            font-size: 43px;
            font-weight: 800;
            color: white;
            letter-spacing: -1px;
        ">
            🌦️ WEATHER INTELLIGENCE ML
        </div>

        <div style="
            font-size: 17px;
            color: #c7d6ef;
            margin-top: 8px;
        ">
            Real-time Weather Analytics &
            Machine Learning Forecasting
        </div>

    </div>
    """
)


# ============================================================
# CITY SEARCH
# ============================================================

search_col1, search_col2, search_col3 = (
    st.columns([5, 1.5, 1.5])
)


with search_col1:

    city = st.text_input(
        "City",

        value="Vijayawada",

        placeholder="Enter city name",

        label_visibility="collapsed"
    )


with search_col2:

    search_button = st.button(
        "🔎 Search Weather",
        use_container_width=True
    )


with search_col3:

    refresh_button = st.button(
        "🔄 Refresh",
        use_container_width=True
    )


# ============================================================
# SEARCH
# ============================================================

if search_button:

    if not city.strip():

        st.error(
            "Please enter a city."
        )

    else:

        try:

            with st.spinner(
                "Searching location..."
            ):

                location = geocode_city(
                    city.strip()
                )


            if location is None:

                st.error(
                    "City not found."
                )

            else:

                st.session_state.location = (
                    location
                )

                st.session_state.weather = None

                st.session_state.historical_df = None

                st.session_state.prediction = None

                st.rerun()


        except Exception as e:

            st.error(
                f"Location error: {e}"
            )


# ============================================================
# REFRESH
# ============================================================

if refresh_button:

    st.session_state.weather = None

    st.session_state.historical_df = None

    st.session_state.prediction = None

    st.rerun()


# ============================================================
# LOCATION CHECK
# ============================================================

if st.session_state.location is None:

    st.info(
        "📍 Search for a city to begin."
    )

    st.stop()


location = (
    st.session_state.location
)


latitude = location["latitude"]

longitude = location["longitude"]

city_name = location["name"]

country = location["country"]

state = location.get(
    "admin1"
)


if state:

    location_name = (
        f"{city_name}, "
        f"{state}, "
        f"{country}"
    )

else:

    location_name = (
        f"{city_name}, "
        f"{country}"
    )


# ============================================================
# CURRENT WEATHER
# ============================================================

if st.session_state.weather is None:

    try:

        with st.spinner(
            "Fetching current weather..."
        ):

            st.session_state.weather = (
                get_current_weather(
                    latitude,
                    longitude
                )
            )

    except Exception as e:

        st.error(
            f"Weather API error: {e}"
        )


weather = (
    st.session_state.weather
)


if weather is None:

    st.error(
        "Weather data unavailable."
    )

    st.stop()


# ============================================================
# WEATHER VALUES
# ============================================================

temperature = weather.get(
    "temperature",
    0
)

humidity = weather.get(
    "humidity",
    0
)

wind = weather.get(
    "wind_speed",
    0
)

pressure = weather.get(
    "pressure",
    0
)

cloud = weather.get(
    "cloud_cover",
    0
)

precipitation = weather.get(
    "precipitation",
    0
)

observation_time = weather.get(
    "time",
    "N/A"
)


# ============================================================
# CURRENT WEATHER CARD
# ============================================================

st.html(
    f"""
    <div style="
        background: rgba(8,25,58,0.78);
        border: 1px solid rgba(150,190,255,0.25);
        border-radius: 22px;
        padding: 30px;
        margin-top: 25px;
        box-shadow: 0 15px 40px rgba(0,0,0,0.28);
    ">

        <div style="
            font-size: 28px;
            font-weight: 750;
            color: white;
        ">
            📍 {location_name}
        </div>

        <div style="
            color: #afc2e0;
            font-size: 14px;
            margin-top: 7px;
        ">
            Latitude:
            {latitude:.5f}°

            &nbsp;&nbsp;&nbsp;

            Longitude:
            {longitude:.5f}°
        </div>

        <div style="
            margin-top: 30px;
            color: #9fc9ff;
            font-size: 13px;
            font-weight: 700;
            letter-spacing: 1px;
        ">
            CURRENT TEMPERATURE
        </div>

        <div style="
            font-size: 65px;
            font-weight: 800;
            color: white;
            margin-top: 5px;
        ">
            {temperature:.1f}°C
        </div>

        <span style="
            display: inline-block;
            background: rgba(50,230,160,0.13);
            border: 1px solid rgba(50,230,160,0.35);
            color: #50efb0;
            padding: 7px 14px;
            border-radius: 50px;
            font-size: 13px;
            font-weight: 700;
        ">
            ✓ Live Weather Data
        </span>

        <div style="
            color: #9fb1cf;
            font-size: 13px;
            margin-top: 18px;
        ">
            🕒 Observation Time:
            {observation_time}
        </div>

    </div>
    """
)


# ============================================================
# CURRENT CONDITIONS
# ============================================================

st.html(
    """
    <div style="
        color: white;
        font-size: 27px;
        font-weight: 750;
        margin-top: 32px;
        margin-bottom: 15px;
    ">
        🌤️ Current Conditions
    </div>
    """
)


metrics = st.columns(5)


with metrics[0]:

    st.metric(
        "💧 Humidity",
        f"{humidity:.0f}%"
    )


with metrics[1]:

    st.metric(
        "💨 Wind Speed",
        f"{wind:.1f} km/h"
    )


with metrics[2]:

    st.metric(
        "🔽 Pressure",
        f"{pressure:.1f} hPa"
    )


with metrics[3]:

    st.metric(
        "☁️ Cloud Cover",
        f"{cloud:.0f}%"
    )


with metrics[4]:

    st.metric(
        "🌧️ Precipitation",
        f"{precipitation:.1f} mm"
    )


# ============================================================
# HISTORICAL WEATHER
# ============================================================

if st.session_state.historical_df is None:

    try:

        with st.spinner(
            "Loading historical weather..."
        ):

            st.session_state.historical_df = (
                get_historical_weather(
                    latitude,
                    longitude,
                    past_days=2
                )
            )

    except Exception as e:

        st.error(
            f"Historical weather error: {e}"
        )


historical_df = (
    st.session_state.historical_df
)


if historical_df is not None:

    historical_df = (
        historical_df.copy()
    )

    historical_df["time"] = (
        pd.to_datetime(
            historical_df["time"]
        )
    )


# ============================================================
# TEMPERATURE CHART
# ============================================================

if historical_df is not None:

    st.html(
        """
        <div style="
            color: white;
            font-size: 27px;
            font-weight: 750;
            margin-top: 32px;
            margin-bottom: 12px;
        ">
            📈 Temperature Analysis
        </div>
        """
    )


    temperature_chart = (
        historical_df[
            [
                "time",
                "temperature"
            ]
        ]
        .copy()
        .set_index("time")
    )


    st.line_chart(
        temperature_chart,
        y="temperature",
        height=350
    )


# ============================================================
# AI FORECAST
# ============================================================

st.html(
    """
    <div style="
        color: white;
        font-size: 27px;
        font-weight: 750;
        margin-top: 35px;
        margin-bottom: 15px;
    ">
        🤖 AI Temperature Forecast
    </div>
    """
)


if historical_df is not None:

    try:

        if (
            st.session_state.prediction
            is None
        ):

            with st.spinner(
                "Running Random Forest..."
            ):

                st.session_state.prediction = (
                    predict_next_hour(
                        historical_df
                    )
                )


        prediction = (
            st.session_state.prediction
        )


        change = (
            prediction - temperature
        )


        forecast_metrics = (
            st.columns(3)
        )


        with forecast_metrics[0]:

            st.metric(
                "Current",
                f"{temperature:.1f} °C"
            )


        with forecast_metrics[1]:

            st.metric(
                "🤖 Next Hour",
                f"{prediction:.1f} °C"
            )


        with forecast_metrics[2]:

            st.metric(
                "Expected Change",
                f"{change:+.1f} °C"
            )


        if change > 0.5:

            message = (
                "Temperature is expected "
                "to increase."
            )

        elif change < -0.5:

            message = (
                "Temperature is expected "
                "to decrease."
            )

        else:

            message = (
                "Temperature is expected "
                "to remain relatively stable."
            )


        st.info(
            "🔎 AI Interpretation: "
            + message
        )


    except Exception as e:

        st.error(
            f"Prediction error: {e}"
        )


# ============================================================
# FEATURE IMPORTANCE
# ============================================================

st.html(
    """
    <div style="
        color: white;
        font-size: 27px;
        font-weight: 750;
        margin-top: 35px;
        margin-bottom: 12px;
    ">
        🧠 ML Feature Importance
    </div>

    <div style="
        color: #aebfdb;
        font-size: 14px;
        margin-bottom: 15px;
    ">
        Features ranked by their contribution
        to the Random Forest model.
    </div>
    """
)


try:

    importance_df = (
        get_feature_importance()
    )


    top_features = (
        importance_df
        .head(10)
        .copy()
    )


    st.bar_chart(
        top_features.set_index(
            "feature"
        )[
            ["importance"]
        ],
        height=400
    )


    st.dataframe(
        top_features,
        use_container_width=True,
        hide_index=True
    )


except Exception as e:

    st.error(
        f"Feature importance error: {e}"
    )


# ============================================================
# MODEL COMPARISON
# ============================================================

st.html(
    """
    <div style="
        color: white;
        font-size: 27px;
        font-weight: 750;
        margin-top: 35px;
        margin-bottom: 12px;
    ">
        🏆 Model Comparison
    </div>

    <div style="
        color: #aebfdb;
        font-size: 14px;
        margin-bottom: 15px;
    ">
        Performance of the evaluated regression models
        on the same chronological test dataset.
    </div>
    """
)


display_comparison = (
    model_comparison
    .copy()
)


display_comparison["MAE"] = (
    display_comparison["MAE"]
    .round(4)
)

display_comparison["RMSE"] = (
    display_comparison["RMSE"]
    .round(4)
)

display_comparison["R2"] = (
    display_comparison["R2"]
    .round(4)
)


st.dataframe(
    display_comparison,
    use_container_width=True,
    hide_index=True
)


# ============================================================
# BEST MODEL CARD
# ============================================================

best_row = (
    model_comparison
    .sort_values("RMSE")
    .iloc[0]
)


st.html(
    f"""
    <div style="
        background:
            linear-gradient(
                135deg,
                rgba(15,80,120,0.75),
                rgba(50,45,120,0.75)
            );

        border:
            1px solid
            rgba(150,200,255,0.30);

        border-radius: 20px;

        padding: 25px;

        margin-top: 18px;
    ">

        <div style="
            color: #9fc9ff;
            font-size: 13px;
            font-weight: 700;
            letter-spacing: 1px;
        ">
            SELECTED PRODUCTION MODEL
        </div>

        <div style="
            color: white;
            font-size: 30px;
            font-weight: 800;
            margin-top: 5px;
        ">
            🏆 {best_row["Model"]}
        </div>

        <div style="
            display: flex;
            gap: 45px;
            margin-top: 20px;
            flex-wrap: wrap;
        ">

            <div>
                <div style="color:#aebfdb;">
                    MAE
                </div>

                <div style="
                    color:white;
                    font-size:23px;
                    font-weight:700;
                ">
                    {best_row["MAE"]:.4f}
                </div>
            </div>

            <div>
                <div style="color:#aebfdb;">
                    RMSE
                </div>

                <div style="
                    color:white;
                    font-size:23px;
                    font-weight:700;
                ">
                    {best_row["RMSE"]:.4f}
                </div>
            </div>

            <div>
                <div style="color:#aebfdb;">
                    R²
                </div>

                <div style="
                    color:white;
                    font-size:23px;
                    font-weight:700;
                ">
                    {best_row["R2"]:.4f}
                </div>
            </div>

        </div>

    </div>
    """
)


# ============================================================
# MODEL EVALUATION
# ============================================================

with st.expander(
    "📊 Model Evaluation Details"
):

    st.markdown(
        f"""
### Final Random Forest Performance

**Mean Absolute Error (MAE)**

`{model_metadata["mae"]:.6f} °C`

**Root Mean Squared Error (RMSE)**

`{model_metadata["rmse"]:.6f} °C`

**R² Score**

`{model_metadata["r2"]:.6f}`

The model uses **{model_metadata["n_features"]} engineered features**.

### Interpretation

The Random Forest model achieved an R² score of approximately
**{model_metadata["r2"] * 100:.2f}%**, indicating a strong relationship
between the engineered weather features and the next-hour temperature
target on the held-out test data.
"""
    )


# ============================================================
# PROJECT PIPELINE
# ============================================================

st.html(
    """
    <div style="
        color: white;
        font-size: 27px;
        font-weight: 750;
        margin-top: 35px;
        margin-bottom: 15px;
    ">
        🔄 ML Pipeline
    </div>

    <div style="
        background: rgba(8,25,55,0.78);
        border: 1px solid rgba(150,190,255,0.25);
        border-radius: 18px;
        padding: 25px;
        color: #dceaff;
        font-size: 16px;
        line-height: 2;
    ">

        🌐 Real Weather API
        →
        📥 Data Collection
        →
        🧹 Preprocessing
        →
        ⚙️ Feature Engineering
        →
        🤖 Model Comparison
        →
        🏆 Random Forest
        →
        🌡️ Forecast

    </div>
    """
)


# ============================================================
# ABOUT
# ============================================================

with st.expander(
    "📌 About This Project"
):

    st.markdown(
        """
## Weather Intelligence ML

An end-to-end Data Science and Machine Learning
application using real-world weather API data.

### Main Components

- Real-time weather API integration
- Historical weather analysis
- Data preprocessing
- Temporal feature engineering
- Lag and rolling features
- Regression model comparison
- Random Forest forecasting
- Feature importance analysis
- Interactive Streamlit dashboard

### Models Evaluated

- Linear Regression
- Random Forest
- Gradient Boosting

### Final Model

Random Forest Regressor
"""
    )


# ============================================================
# FOOTER
# ============================================================

st.html(
    """
    <div style="
        text-align: center;
        color: #9eb0cf;
        font-size: 13px;
        padding-top: 30px;
        padding-bottom: 10px;
    ">

        🌦️ Weather Intelligence ML

        <br>

        Real API • Python • Pandas • Scikit-learn •
        Random Forest • Streamlit

        <br><br>

        End-to-End Data Science + Machine Learning Project

    </div>
    """
)