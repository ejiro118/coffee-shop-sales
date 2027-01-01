"""Coffee shop sales: clean, check, summarise and forecast daily revenue.
Run:  pip install pandas numpy openpyxl
      python coffee_pipeline.py
"""
import numpy as np
import pandas as pd

FILE = "Coffee_Shop_Sales_2_.xlsx"

# 1. Load
df = pd.read_excel(FILE, sheet_name="Clean_Data")

# 2. Clean (safe to run on already-clean data)
text = df["product_detail"].str.strip()
df["product_detail"] = text.str.replace("Jamacian", "Jamaican").str.replace("Carmel", "Caramel")

# 3. Check: stop if something is wrong
assert df["transaction_id"].is_unique, "Repeated transaction IDs"
assert (df[["transaction_qty", "unit_price"]] > 0).all().all(), "Bad quantity or price"

# 4. Summarise
df["revenue"] = df["transaction_qty"] * df["unit_price"]
print(f"Transactions: {len(df):,}")
print(f"Total revenue: ${df['revenue'].sum():,.2f}")
daily = df.groupby("transaction_date")["revenue"].sum()
daily.to_csv("daily_revenue.csv")

# 5. Forecast: learn from January-May, test on June
train, test = daily[:"2023-05-31"], daily["2023-06-01":]

# Simple baseline: each June day equals the average of the last 28 training days
baseline = np.full(len(test), train.tail(28).mean())

# Model: straight-line growth over time, adjusted for day of the week
x = np.arange(len(train))
slope, start = np.polyfit(x, train.values, 1)
trend = start + slope * x
weekday_factor = (train / trend).groupby(train.index.dayofweek).mean()
future = np.arange(len(train), len(daily))
model = (start + slope * future) * weekday_factor.loc[test.index.dayofweek].values

# 6. Measure: average error (lower is better)
for name, pred in [("Baseline", baseline), ("Trend model", model)]:
    error = np.abs(test.values - pred)
    print(f"{name}: off by ${error.mean():,.0f} a day ({(error / test.values).mean():.1%})")

pd.DataFrame({"actual": test, "forecast": model.round(2)}).to_csv("june_forecast.csv")
