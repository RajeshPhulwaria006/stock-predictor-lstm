import sqlite3
import pandas as pd

# connect to your database
conn1 = sqlite3.connect("stocks.db")
conn2 = sqlite3.connect("predictions.db")

# read table into pandas dataframe
df1 = pd.read_sql("SELECT * FROM stock_data;", conn1)
df2 = pd.read_sql("SELECT * FROM stock_predictions;", conn2)

# stocks export to Excel
print("Stocks data:\n")
df1.to_excel("readableStocks.xlsx", index=False)
print(df1)
conn1.close()

# prediction export to Excel
print("predicted data:\n")
df2.to_excel("readablePrediction.xlsx", index=False)
print(df2)
conn2.close()
