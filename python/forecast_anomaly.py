import pandas as pd
import numpy as np
import os

base = os.path.expanduser(r"~\Documents\FPA_Project")
src = os.path.join(base, "data", "clean", "financial_with_simulated.csv")
out_fc = os.path.join(base, "data", "clean", "forecast_monthly.csv")
out_an = os.path.join(base, "data", "clean", "anomalies.csv")

df = pd.read_csv(src, parse_dates=["date"])

# 1. Monthly totals (saare countries ka jama)
monthly = (df.groupby(["year", "month_number"], as_index=False)
             .agg(sales=("sales", "sum"), profit=("profit", "sum"), cogs=("cogs", "sum")))
monthly["t"] = range(1, len(monthly) + 1)

# 2. Forecast: linear trend, agle 6 mahine
slope, intercept = np.polyfit(monthly["t"], monthly["sales"], 1)
last_year = int(monthly["year"].iloc[-1])
last_month = int(monthly["month_number"].iloc[-1])
last_t = int(monthly["t"].iloc[-1])

rows = []
for i in range(1, 7):
    t = last_t + i
    m = last_month + i
    yr = last_year + (m - 1) // 12
    mn = (m - 1) % 12 + 1
    pred = max(intercept + slope * t, 0)
    rows.append({"year": yr, "month_number": mn, "t": t,
                 "forecast_sales": round(pred, 2)})

fc = pd.DataFrame(rows)
fc.to_csv(out_fc, index=False)

# 3. Anomalies: row level (profit ka z-score)
df["z_profit"] = (df["profit"] - df["profit"].mean()) / df["profit"].std()
anom = df[(df["z_profit"].abs() > 2) | (df["profit"] < 0)][
    ["date", "country", "product", "segment", "sales", "cogs", "profit", "z_profit"]
].copy()
anom["z_profit"] = anom["z_profit"].round(2)
anom.to_csv(out_an, index=False)

# 4. Monthly anomalies (sales ka z-score)
monthly["z_sales"] = ((monthly["sales"] - monthly["sales"].mean())
                      / monthly["sales"].std()).round(2)
monthly_flags = monthly[monthly["z_sales"].abs() > 1.5]

print("Monthly totals:")
print(monthly[["year", "month_number", "sales", "profit"]].to_string(index=False))
print("\nSlope per month:", round(slope, 2))
print("\nForecast (agle 6 mahine):")
print(fc.to_string(index=False))
print("\nAnomaly rows (row level):", len(anom))
print("Monthly anomalies:")
print(monthly_flags[["year", "month_number", "sales", "z_sales"]].to_string(index=False))
print("\nSaved:", out_fc)
print("Saved:", out_an)
