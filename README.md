### 🚀 Project Overview

This project predicts Tesla’s next-day closing price using historical market data from Yahoo Finance (yfinance API).

### 📊 Dataset

Source: Yahoo Finance

Stock: TSLA

Period: 2018 – 2025

Features Used:

Open

High

Low

Volume

Target:

Next-day Close price (shifted by 1 day)

### ⚙️ Methodology

Chronological 80/20 train-test split (no data leakage)

Random Forest Regressor

Evaluation using MAE and R²

Baseline comparison with naive persistence model

### 🔍 Key Insight

The naive baseline slightly outperformed the ML model, highlighting the strong autocorrelation present in short-term stock prices.

This demonstrates an important financial modeling principle:

Simple persistence models can be powerful benchmarks in time-series forecasting.

### 🛠 Tech Stack

Python • Pandas • NumPy • Scikit-Learn • yfinance • Matplotlib • Joblib