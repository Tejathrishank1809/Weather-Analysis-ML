# 🌦️ Weather Intelligence ML

### Real-Time Weather Analytics & Machine Learning-Based Temperature Forecasting

Weather Intelligence ML is a Python-based Data Science and Machine Learning application that combines real-time weather data, historical weather analysis, data visualization, and machine learning to analyze weather conditions and predict temperature.

The project provides an interactive Streamlit dashboard where users can search for a city and explore weather information, historical temperature trends, and machine learning predictions.

---

## 🚀 Project Overview

Weather conditions change continuously and can be difficult to analyze using raw weather data alone.

This project addresses that problem by combining:

- Real-time weather API data
- Historical weather datasets
- Data preprocessing
- Exploratory Data Analysis
- Data visualization
- Machine Learning
- Interactive Streamlit interface

The system uses weather features such as temperature, humidity, precipitation, pressure, wind speed, cloud cover, and visibility for analysis and prediction.

---

## 🎯 Objectives

The main objectives of the project are:

1. Collect weather information using a weather API.
2. Process and clean weather datasets.
3. Perform exploratory data analysis.
4. Visualize historical weather patterns.
5. Compare multiple machine learning models.
6. Predict temperature using the best-performing model.
7. Build an interactive web-based dashboard.
8. Provide an easy-to-use interface for weather analysis.

---

## ✨ Key Features

### 🌍 Location Search

Users can enter a city name and retrieve weather information for that location.

### 🌤️ Real-Time Weather Analysis

The application displays current weather information including:

- Temperature
- Humidity
- Wind speed
- Atmospheric pressure
- Cloud cover
- Precipitation
- Geographic coordinates

### 📈 Historical Weather Analysis

Historical weather data is processed and visualized to identify temperature patterns and changes over time.

### 🤖 Machine Learning Prediction

The system uses machine learning models to predict the next-hour temperature.

### 📊 Model Comparison

Three regression models were evaluated:

- Linear Regression
- Gradient Boosting
- Random Forest

### ⭐ Random Forest

Random Forest achieved the best performance among the evaluated models and is used as the primary prediction model.

### 🎨 Interactive Dashboard

The application is implemented using Streamlit with a weather-themed user interface.

---

# 🧠 Machine Learning

## Input Features

The model uses weather-related features including:

- Temperature
- Relative humidity
- Precipitation
- Surface pressure
- Wind speed
- Cloud cover
- Visibility

The target variable is the temperature for the prediction period.

---

## 🔬 Models Evaluated

### 1. Linear Regression

A baseline regression model used to establish a simple relationship between weather features and temperature.

### 2. Gradient Boosting

An ensemble learning method that combines multiple weak prediction models to improve overall performance.

### 3. Random Forest

An ensemble learning algorithm that combines multiple decision trees and was selected as the final prediction model based on evaluation performance.

---

# 📊 Model Performance

The models were evaluated using:

- MAE — Mean Absolute Error
- RMSE — Root Mean Squared Error
- R² Score — Coefficient of Determination

| Model | MAE | RMSE | R² |
|---|---:|---:|---:|
| **Random Forest** | **0.3529** | **0.5649** | **0.9726** |
| Gradient Boosting | 0.3862 | 0.5915 | 0.9699 |
| Linear Regression | 0.4141 | 0.6191 | 0.9671 |

### 🏆 Best Model

**Random Forest**

- MAE: **0.3529**
- RMSE: **0.5649**
- R²: **0.9726**

The Random Forest model achieved the lowest MAE and RMSE and the highest R² score among the evaluated models.

---

# 🏗️ System Architecture

```text
                 ┌──────────────────────┐
                 │      User Input      │
                 │     City / Location  │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │   Weather API Layer  │
                 │     Open-Meteo API   │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │ Data Processing      │
                 │ Cleaning & Transform │
                 └──────────┬───────────┘
                            │
                ┌───────────┴───────────┐
                ▼                       ▼
       ┌─────────────────┐     ┌──────────────────┐
       │ Historical Data │     │ Current Weather  │
       │    Analysis     │     │     Analysis     │
       └────────┬────────┘     └────────┬─────────┘
                │                       │
                └───────────┬───────────┘
                            ▼
                 ┌──────────────────────┐
                 │ Machine Learning     │
                 │ Random Forest Model  │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │ Temperature          │
                 │ Prediction           │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │ Streamlit Dashboard  │
                 │ Visualization & UI   │
                 └──────────────────────┘