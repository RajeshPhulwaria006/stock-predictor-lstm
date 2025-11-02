# Install dependencies if needed:
# pip install yfinance pandas numpy matplotlib scikit-learn tensorflow sqlalchemy

import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"  # Suppress TF warnings

import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import sqlite3
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras.models import Sequential  # type: ignore
from tensorflow.keras.layers import LSTM, Dense, Dropout  # type: ignore
from datetime import datetime

# -------------------------------
# 1. Fetch & Save Stock Data
# -------------------------------
ticker = "AAPL"
data = yf.download(ticker, start="2025-01-01", end="2025-10-24")

# Flatten MultiIndex columns (yfinance sometimes returns them)
if isinstance(data.columns, pd.MultiIndex):
    data.columns = [col[0] for col in data.columns]

print("Columns after flattening:", data.columns)

# Save into main DB
conn_main = sqlite3.connect("stocks.db")
data.to_sql("stock_data", conn_main, if_exists="replace", index=True)
conn_main.close()
print("Stock data saved into stocks.db")

# -------------------------------
# 2. Load Data for Training
# -------------------------------
conn_main = sqlite3.connect("stocks.db")
df = pd.read_sql("SELECT * FROM stock_data", conn_main, parse_dates=["Date"])
df.set_index("Date", inplace=True)
conn_main.close()

print("Columns in DataFrame:", df.columns)

# -------------------------------
# 3. Preprocess Data
# -------------------------------
if "Close" in df.columns:
    close_prices = df["Close"].values.reshape(-1, 1)
elif "Adj Close" in df.columns:
    close_prices = df["Adj Close"].values.reshape(-1, 1)
else:
    raise KeyError(f"Expected 'Close' or 'Adj Close'. Found: {df.columns}")

scaler = MinMaxScaler(feature_range=(0, 1))
scaled_data = scaler.fit_transform(close_prices)

prediction_days = 60
X, y = [], []
for i in range(prediction_days, len(scaled_data)):
    X.append(scaled_data[i - prediction_days:i, 0])
    y.append(scaled_data[i, 0])

X, y = np.array(X), np.array(y)
X = np.reshape(X, (X.shape[0], X.shape[1], 1))

# -------------------------------
# 4. Build LSTM Model
# -------------------------------
model = Sequential()
model.add(LSTM(units=50, return_sequences=True, input_shape=(X.shape[1], 1)))
model.add(Dropout(0.2))
model.add(LSTM(units=50, return_sequences=False))
model.add(Dropout(0.2))
model.add(Dense(units=1))

model.compile(optimizer="adam", loss="mean_squared_error")

# -------------------------------
# 5. Train Model
# -------------------------------
model.fit(X, y, epochs=20, batch_size=32, verbose=1)

# -------------------------------
# 6. Make Next-Day Prediction
# -------------------------------
last_60_days = scaled_data[-prediction_days:]
X_test = np.array([last_60_days])
X_test = np.reshape(X_test, (X_test.shape[0], X_test.shape[1], 1))

predicted_price = model.predict(X_test)
predicted_price = scaler.inverse_transform(predicted_price)

predicted_value = float(predicted_price[0][0])
today = datetime.now().strftime("%Y-%m-%d")

print(f"Predicted Next Day Price for {ticker}: {predicted_value:.2f} USD")

# -------------------------------
# 7. Save Prediction into DB
# -------------------------------
conn_pred = sqlite3.connect("predictions.db")
cursor = conn_pred.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS stock_predictions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ticker TEXT,
    prediction_date TEXT,
    predicted_price REAL
)
""")

cursor.execute("""
INSERT INTO stock_predictions (ticker, prediction_date, predicted_price)
VALUES (?, ?, ?)
""", (ticker, today, predicted_value))

conn_pred.commit()
conn_pred.close()
print("Prediction saved into predictions.db")

# -------------------------------
# 8. Visualization
# -------------------------------
plt.figure(figsize=(10, 6))
plt.plot(df.index, df["Close"], label="Actual Price")
plt.axhline(y=predicted_value, color="r", linestyle="dashed", label="Predicted Next Day")
plt.title(f"{ticker} Stock Price Prediction with LSTM")
plt.xlabel("Date")
plt.ylabel("Price (USD)")
plt.legend()
plt.show()
