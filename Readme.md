# 📈 Stock Price Prediction & Analysis (LSTM-Based)

A Python project that fetches live stock market data, trains an **LSTM (Long Short-Term Memory)** neural network to predict the next day’s closing price, and visualizes both historical and predicted data.  
All fetched data and predictions are saved into **SQLite databases**, enabling efficient data management and future analysis.

---

## 🧠 Overview

This project combines **data engineering**, **machine learning**, and **financial analytics** to:
- Retrieve live or historical stock data using the `yfinance` API
- Store and manage records in SQLite databases
- Train an LSTM neural network on closing prices
- Predict the next day’s stock price
- Visualize both actual and predicted trends

---

## ⚙️ Features

- ✅ **Automated Data Fetching:** Pulls stock data (e.g., AAPL) from Yahoo Finance  
- 🗄️ **Database Storage:** Saves raw data to `stocks.db` and predictions to `predictions.db`  
- 🤖 **Deep Learning:** Uses LSTM model from TensorFlow/Keras for sequential time-series forecasting  
- 🔄 **Data Scaling:** Normalizes input data with MinMaxScaler for stable model performance  
- 📊 **Visualization:** Displays stock trend graph with predicted price overlay  
- 💾 **Persistent Logging:** Maintains a record of every prediction with timestamp  

---

## 🧰 Tech Stack

| Component | Description |
|------------|--------------|
| **Language** | Python |
| **Data Source** | Yahoo Finance (`yfinance`) |
| **Libraries** | Pandas, NumPy, Matplotlib, Scikit-learn, TensorFlow |
| **Database** | SQLite |
| **Model Type** | LSTM Neural Network |

---

## 🪜 Installation

1. **Clone this repository:**
   ```bash
   git clone https://github.com/<your-username>/stock-predictor-lstm.git
   cd stock-predictor-lstm
