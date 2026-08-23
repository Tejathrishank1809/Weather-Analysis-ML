# 🌦️ Weather Intelligence ML

### Real-Time Weather Analytics & Machine Learning-Based Temperature Forecasting

Weather Intelligence ML is a Python-based Data Science and Machine Learning application that combines real-time weather data, historical weather analysis, data visualization, and machine learning to analyze weather conditions and predict temperature.

The project provides an interactive Streamlit dashboard where users can search for a city and explore weather information, historical temperature trends, and machine learning predictions.

---

# 🚀 Project Overview

Weather conditions change continuously and can be difficult to analyze using raw weather data alone.

This project addresses that problem by combining:

- 🌍 Real-time weather API data
- 📊 Historical weather datasets
- 🧹 Data preprocessing
- 🔎 Exploratory Data Analysis
- 📈 Data visualization
- 🤖 Machine Learning
- 🖥️ Interactive Streamlit dashboard

The system uses weather features such as temperature, humidity, precipitation, pressure, wind speed, cloud cover, and visibility for analysis and prediction.

---

# 🎯 Objectives

The main objectives of the project are:

1. Collect weather information using a weather API.
2. Process and clean weather datasets.
3. Perform exploratory data analysis.
4. Visualize historical weather patterns.
5. Compare multiple machine learning models.
6. Predict temperature using the best-performing model.
7. Build an interactive web-based dashboard.
8. Provide an easy-to-use interface for weather analysis.
9. Make the project reproducible through GitHub and Git LFS.

---

# ✨ Key Features

## 🌍 Location Search

Users can enter a city name and retrieve weather information for that location.

## 🌤️ Real-Time Weather Analysis

The application displays weather information including:

- Temperature
- Humidity
- Wind speed
- Atmospheric pressure
- Cloud cover
- Precipitation
- Geographic coordinates

## 📈 Historical Weather Analysis

Historical weather data is processed and visualized to identify temperature patterns and changes over time.

## 🤖 Machine Learning Prediction

The system uses machine learning models to predict temperature.

## 📊 Model Comparison

Three regression models were evaluated:

- Linear Regression
- Gradient Boosting
- Random Forest

## ⭐ Random Forest

Random Forest achieved the best performance among the evaluated models and is used as the primary prediction model.

## 🎨 Interactive Dashboard

The application is implemented using Streamlit with a weather-themed user interface and background imagery.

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

# 🔬 Machine Learning Models

## 1. Linear Regression

A baseline regression model used to establish a simple relationship between weather features and temperature.

## 2. Gradient Boosting

An ensemble learning method that combines multiple weak prediction models to improve prediction performance.

## 3. Random Forest

An ensemble learning algorithm that combines multiple decision trees and achieved the best performance among the evaluated models.

---

# 📊 Model Performance

The models were evaluated using:

- **MAE** — Mean Absolute Error
- **RMSE** — Root Mean Squared Error
- **R² Score** — Coefficient of Determination

| Model | MAE | RMSE | R² |
|---|---:|---:|---:|
| 🏆 **Random Forest** | **0.3529** | **0.5649** | **0.9726** |
| Gradient Boosting | 0.3862 | 0.5915 | 0.9699 |
| Linear Regression | 0.4141 | 0.6191 | 0.9671 |

## 🏆 Best Model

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
                 │   Data Processing    │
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
```

---

# 🔄 Project Workflow

```text
Weather API
     ↓
Data Collection
     ↓
Data Cleaning
     ↓
Exploratory Data Analysis
     ↓
Feature Preparation
     ↓
Train/Test Split
     ↓
Model Training
     ↓
Model Comparison
     ↓
Random Forest Selection
     ↓
Prediction
     ↓
Streamlit Visualization
```

---

# 📸 Application Screenshots

## 🖥️ Main Dashboard

The Weather Intelligence ML dashboard provides an interactive interface for searching locations and viewing weather information.

![Weather Intelligence ML Dashboard](screenshots/dashboard.png)

---

## 🌤️ Weather Results

The application retrieves weather information for the selected location and displays the available weather parameters.

![Weather Results](screenshots/weather-results.png)

---

## 🤖 Machine Learning Results

The machine learning section presents the temperature prediction and model-related results generated by the system.

![Machine Learning Results](screenshots/ml-results.png)

---

# 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data processing |
| NumPy | Numerical computation |
| Scikit-learn | Machine Learning |
| Streamlit | Web application |
| Open-Meteo API | Weather data |
| Matplotlib | Data visualization |
| Joblib / Pickle | Model storage |
| Jupyter Notebook | Data analysis |
| Git | Version control |
| GitHub | Source-code hosting |
| Git LFS | Large ML model storage |

---

# 📁 Project Structure

```text
Weather-Analysis-ML/
│
├── app/
│   ├── app.py
│   ├── predictor.py
│   ├── weather_api.py
│   └── assets/
│       └── weather_bg.png
│
├── data/
│   ├── cleaned_weather_data.csv
│   ├── raw_weather_data.csv
│   └── weather_data.csv
│
├── models/
│   ├── feature_columns.pkl
│   ├── model_metadata.pkl
│   └── random_forest_weather_model.pkl
│
├── notebooks/
│   ├── Exploratory Data Analysis.ipynb
│   ├── 10_Model_Comparison.ipynb
│   └── Weather_Analysis_ML.ipynb
│
├── results/
│   ├── actual_vs_predicted.csv
│   ├── feature_importance.csv
│   ├── model_comparison.csv
│   ├── prediction_errors_over_time.csv
│   ├── prediction_results.csv
│   └── random_forest_evaluation.csv
│
├── screenshots/
│   ├── dashboard.png
│   ├── weather-results.png
│   └── ml-results.png
│
├── .gitignore
├── .gitattributes
├── README.md
└── requirements.txt
```

---

# 💻 Installation

## 1. Clone the Repository

Clone the Weather Intelligence ML repository from GitHub.

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

Then enter the project directory:

```bash
cd Weather-Analysis-ML
```

---

## 2. Create a Virtual Environment

### Windows

```bash
python -m venv venv
```

Activate the environment:

```bash
venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Run the Application

```bash
streamlit run app/app.py
```

The Streamlit application will open in your browser.

---

# 📌 Git LFS

The trained Random Forest model is approximately **203 MB** and is therefore stored using Git Large File Storage (Git LFS).

The tracked model is:

```text
models/random_forest_weather_model.pkl
```

Git LFS is used to manage this large machine learning model without exceeding GitHub's normal file-size limitations.

To initialize Git LFS:

```bash
git lfs install
```

After cloning the repository, Git LFS retrieves the large model automatically.

---

# 📊 Project Results

The project successfully demonstrates:

- ✅ Real-time weather data retrieval
- ✅ Historical weather analysis
- ✅ Weather feature processing
- ✅ Machine learning model training
- ✅ Regression model comparison
- ✅ Temperature prediction
- ✅ Interactive visualization
- ✅ Streamlit web application
- ✅ GitHub version control
- ✅ Git LFS model management
- ✅ Reproducible project setup

The Random Forest model achieved an R² score of approximately **0.9726** on the evaluated test data.

---

# 🔎 Model Evaluation Summary

```text
                 MODEL PERFORMANCE

Random Forest
MAE  : 0.3529
RMSE : 0.5649
R²   : 0.9726
       ⭐ BEST MODEL

Gradient Boosting
MAE  : 0.3862
RMSE : 0.5915
R²   : 0.9699

Linear Regression
MAE  : 0.4141
RMSE : 0.6191
R²   : 0.9671
```

---

# 🔮 Future Enhancements

Future versions of the project can include:

- 🌧️ Rainfall prediction
- 🌪️ Severe weather alerts
- 📱 Mobile application
- 🗺️ Interactive weather maps
- 🌍 Multi-location comparison
- 📅 Extended multi-day forecasting
- 🔔 Weather notification system
- ☁️ Cloud-based deployment
- 🧠 Advanced time-series models such as LSTM
- 📡 IoT-based weather sensor integration

---

# 🎓 Academic Applications

This project demonstrates concepts from:

- Data Science
- Machine Learning
- Exploratory Data Analysis
- Data Visualization
- Regression
- Ensemble Learning
- API Integration
- Web Application Development
- Version Control
- Software Project Development

---

# 🧪 Testing

The application has been tested through:

### Application Testing

- ✅ Location search
- ✅ Real-time weather retrieval
- ✅ Historical weather visualization
- ✅ Machine learning prediction
- ✅ Refresh functionality

### Repository Testing

- ✅ Git repository verification
- ✅ GitHub repository verification
- ✅ Git LFS verification
- ✅ Fresh repository cloning
- ✅ Large model retrieval
- ✅ Virtual environment setup
- ✅ Dependency installation
- ✅ Successful Streamlit execution

---

# 📈 Project Development Pipeline

```text
                 WEATHER DATA
                      │
                      ▼
              DATA COLLECTION
                      │
                      ▼
              DATA PREPROCESSING
                      │
                      ▼
                     EDA
                      │
                      ▼
             FEATURE ENGINEERING
                      │
                      ▼
              MODEL DEVELOPMENT
                      │
          ┌───────────┼───────────┐
          ▼           ▼           ▼
       Linear      Gradient    Random
     Regression    Boosting    Forest
          │           │           │
          └───────────┼───────────┘
                      ▼
              MODEL COMPARISON
                      │
                      ▼
             RANDOM FOREST ⭐
                      │
                      ▼
              TEMPERATURE
               PREDICTION
                      │
                      ▼
             STREAMLIT DASHBOARD
```

---

# 🎯 Project Status

## ✅ Completed

The Weather Intelligence ML project has successfully completed:

- Data collection
- Data preprocessing
- Exploratory Data Analysis
- Machine learning development
- Model comparison
- Random Forest model selection
- Prediction pipeline
- Streamlit frontend
- Weather API integration
- Git version control
- GitHub repository
- Git LFS integration
- Fresh clone verification
- Application testing
- Professional documentation
- Application screenshots

### Current Status

**🟢 PROJECT COMPLETED AND TESTED**

---

# 👨‍💻 Project Information

**Project:** Weather Intelligence ML

**Domain:** Data Science & Machine Learning

**Application Area:** Weather Analytics and Temperature Forecasting

**Primary Model:** Random Forest Regression

**Frontend:** Streamlit

**Data Source:** Open-Meteo Weather API

**Version Control:** Git & GitHub

**Large Model Storage:** Git LFS

---

# 📜 License

This project is intended for educational, academic, research, and demonstration purposes.

---

# 🙏 Acknowledgement

Weather data used by the application is obtained through the Open-Meteo weather API.

The project combines data science, machine learning, API integration, and interactive web development to create a practical weather intelligence application.

---

# ⭐ Thank You

Thank you for exploring **Weather Intelligence ML**.

If you find the project useful, consider giving the repository a ⭐ on GitHub.