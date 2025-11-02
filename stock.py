import sqlite3
import pandas as pd

# Connect to DB
conn = sqlite3.connect("stocks.db")

# Show all available tables
print("Tables in DB:\n")

# Load the stock data
df = pd.read_sql("SELECT * FROM stock_data LIMIT 10;", conn)
print("\nFirst 10 rows:\n", df)

conn.close()
