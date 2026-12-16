import pandas as pd
import numpy as np
import os

base = os.path.expanduser(r"~\Documents\FPA_Project")
src = os.path.join(base, "data", "clean", "financial_with_simulated.csv")
out = os.path.join(base, "data", "clean", "budget_vs_actual.csv")
out_sum = os.path.join(base, "data", "clean", "budget_summary_country.csv")

df = pd.read_csv(src)

# 1. Actual sales country aur mahine ke hisaab se
actual = (df.groupby(["country", "year", "month_number"], as_index=False)
            .agg(actual_sales=("sales", "sum"), actual_profit=("profit", "sum")))

# 2. Budget (planning assumption): country ka average monthly sales +/- 5% variation
avg = (actual.groupby("country")["actual_sales"].mean()
             .rename("avg_sales").reset_index())
actual = actual.merge(avg, on="country")
np.random.seed(42)
actual["budget_sales"] = (actual["avg_sales"] *
                          np.random.uniform(0.95, 1.05, len(actual))).round(2)

# 3. Variance aur risk flag
actual["variance"] = (actual["actual_sales"] - actual["budget_sales"]).round(2)
actual["variance_pct"] = (actual["variance"] / actual["budget_sales"] * 100).round(2)
actual["risk_flag"] = np.where(actual["variance_pct"] < -10, "Under budget",
                      np.where(actual["variance_pct"] > 10, "Over budget", "On track"))
actual = actual.drop(columns="avg_sales")
actual.to_csv(out, index=False)

# 4. Country-wise summary
summary = (actual.groupby("country", as_index=False)
                 .agg(actual_sales=("actual_sales", "sum"),
                      budget_sales=("budget_sales", "sum")))
summary["variance"] = (summary["actual_sales"] - summary["budget_sales"]).round(2)
summary["variance_pct"] = (summary["variance"] / summary["budget_sales"] * 100).round(2)
summary.to_csv(out_sum, index=False)

print("Total flags:")
print(actual["risk_flag"].value_counts().to_string())
print("\nCountry-wise summary:")
print(summary.to_string(index=False))
print("\nRed flag rows (Under budget, 10% se zyada):")
print(actual[actual["risk_flag"] == "Under budget"]
      [["country", "year", "month_number", "actual_sales", "budget_sales", "variance_pct"]]
      .to_string(index=False))
print("\nSaved:", out)
print("Saved:", out_sum)
