\# 🌦️ Weather Intelligence ML



An end-to-end Data Science and Machine Learning application for real-time weather analytics and next-hour temperature forecasting using real-world weather API data.



\---



\## 📌 Project Overview



Weather conditions change continuously and contain temporal patterns that can be analyzed using Data Science and Machine Learning techniques.



This project collects real-world weather information through the Open-Meteo API, performs data preprocessing and exploratory analysis, engineers temporal and lag-based features, compares multiple regression algorithms, and deploys the selected model through an interactive Streamlit application.



The final system predicts the temperature for the next hour based on current and historical weather information.



\---



\## 🎯 Objectives



\- Collect real-world weather data through APIs.

\- Perform weather data preprocessing and cleaning.

\- Analyze historical weather patterns.

\- Engineer temporal, lag and rolling features.

\- Compare multiple Machine Learning regression algorithms.

\- Select the best-performing model.

\- Predict next-hour temperature.

\- Analyze feature importance.

\- Provide an interactive web dashboard using Streamlit.



\---



\## 🌐 Data Source



The project uses the Open-Meteo Weather API.



No Kaggle dataset is required for the application.



The data pipeline is:



Real Weather API → Data Processing → Feature Engineering → Machine Learning → Prediction



\---



\## 🧠 Machine Learning Models



Three regression algorithms were evaluated:



\### 1. Linear Regression



Used as a baseline regression model.



\### 2. Random Forest Regressor



An ensemble learning algorithm that combines multiple decision trees.



\### 3. Gradient Boosting Regressor



An ensemble technique that sequentially improves prediction performance using decision trees.



\---



\## 🏆 Model Comparison



The models were evaluated using the same chronological test dataset.



| Model | MAE | RMSE | R² |

|---|---:|---:|---:|

| Random Forest | 0.352906 | 0.564862 | 0.972584 |

| Gradient Boosting | 0.386222 | 0.591548 | 0.969933 |

| Linear Regression | 0.414057 | 0.619116 | 0.967065 |



\### Selected Model



\*\*Random Forest Regressor\*\*



The Random Forest model achieved:



\- MAE: 0.352906 °C

\- RMSE: 0.564862 °C

\- R²: 0.972584



It was selected because it achieved the lowest MAE and RMSE and the highest R² among the evaluated models.



\---



\## ⚙️ Feature Engineering



The project uses multiple types of features.



\### Weather Features



\- Temperature

\- Humidity

\- Precipitation

\- Pressure

\- Wind Speed

\- Cloud Cover



\### Temporal Features



\- Year

\- Month

\- Day

\- Hour

\- Day of Week



\### Cyclical Features



\- Hour Sine

\- Hour Cosine

\- Month Sine

\- Month Cosine



\### Lag Features



\- Temperature Lag 1

\- Temperature Lag 3

\- Temperature Lag 6

\- Temperature Lag 24

\- Humidity Lag 1

\- Pressure Lag 1

\- Wind Speed Lag 1



\### Rolling Features



\- Temperature Rolling Mean 3 Hours

\- Temperature Rolling Mean 6 Hours

\- Temperature Rolling Mean 24 Hours



\### Target



Next-hour temperature.



\---



\## 🔬 Evaluation



The project uses:



\### Mean Absolute Error (MAE)



Measures the average absolute difference between actual and predicted values.



\### Root Mean Squared Error (RMSE)



Measures prediction error while giving greater importance to larger errors.



\### R² Score



Measures how well the model explains the variation in the target variable.



Additional evaluation includes:



\- Actual vs Predicted analysis

\- Prediction error distribution

\- Error over time

\- Feature importance



\---



\## 🖥️ Application Features



The Streamlit application provides:



\- City search

\- Real-time weather information

\- Historical weather visualization

\- Temperature analysis

\- Weather statistics

\- Next-hour temperature prediction

\- Random Forest feature importance

\- ML model comparison

\- Model performance metrics

\- Interactive weather dashboard



\---



\## 🏗️ System Architecture



```text

&#x20;                   ┌─────────────────────┐

&#x20;                   │   Open-Meteo API    │

&#x20;                   └──────────┬──────────┘

&#x20;                              │

&#x20;                              ▼

&#x20;                   ┌─────────────────────┐

&#x20;                   │   Data Collection   │

&#x20;                   └──────────┬──────────┘

&#x20;                              │

&#x20;                              ▼

&#x20;                   ┌─────────────────────┐

&#x20;                   │ Data Preprocessing  │

&#x20;                   └──────────┬──────────┘

&#x20;                              │

&#x20;                              ▼

&#x20;                   ┌─────────────────────┐

&#x20;                   │ Feature Engineering │

&#x20;                   └──────────┬──────────┘

&#x20;                              │

&#x20;                              ▼

&#x20;                ┌────────────────────────────┐

&#x20;                │     Model Comparison       │

&#x20;                │                            │

&#x20;                │ Linear Regression           │

&#x20;                │ Random Forest               │

&#x20;                │ Gradient Boosting           │

&#x20;                └─────────────┬──────────────┘

&#x20;                              │

&#x20;                              ▼

&#x20;                   ┌─────────────────────┐

&#x20;                   │  Random Forest ML   │

&#x20;                   └──────────┬──────────┘

&#x20;                              │

&#x20;                              ▼

&#x20;                   ┌─────────────────────┐

&#x20;                   │ Temperature Forecast│

&#x20;                   └──────────┬──────────┘

&#x20;                              │

&#x20;                              ▼

&#x20;                   ┌─────────────────────┐

&#x20;                   │ Streamlit Dashboard │

&#x20;                   └─────────────────────┘

