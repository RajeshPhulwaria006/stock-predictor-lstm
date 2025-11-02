import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

def view_predictions():
    conn = sqlite3.connect("predictions.db")

    # Check available tables
    print("Tables in DB:\n")

    # Load predictions from correct table
    df = pd.read_sql("SELECT * FROM stock_predictions;", conn)
    print("\nPredicted stock values:\n", df.head(20))  # first 20 rows

    # Plot predictions
    plt.figure(figsize=(8, 5))
    plt.plot(df["prediction_date"], df["predicted_price"], marker="o", color="orange", label="Predicted Price")
    plt.xticks(rotation=45)
    plt.title("Predicted Stock Prices")
    plt.xlabel("Date")
    plt.ylabel("Price")
    plt.legend()
    plt.show()

    conn.close()

if __name__ == "__main__":
    view_predictions()
