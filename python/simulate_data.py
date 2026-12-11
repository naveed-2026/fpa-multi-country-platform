import pandas as pd
import numpy as np
import os

base = os.path.expanduser(r"~\Documents\FPA_Project")
src = os.path.join(base, "data", "clean", "financial_clean.csv")
out = os.path.join(base, "data", "clean", "financial_with_simulated.csv")

np.random.seed(42)
df = pd.read_csv(src, parse_dates=["date"])

base_rows = df[df["country"].isin(["Germany", "France"])]
frames = [df]

for country in ["Netherlands", "Spain", "Italy"]:
    sim = base_rows.sample(n=140, replace=True, random_state=42).copy()
    factor = np.random.uniform(0.9, 1.1, size=len(sim))

    sim["country"] = country
    sim["units_sold"] = (sim["units_sold"] * factor).round(2)
    sim["gross_sales"] = (sim["gross_sales"] * factor).round(2)
    sim["discounts"] = (sim["discounts"] * factor).round(2)
    sim["sales"] = (sim["gross_sales"] - sim["discounts"]).round(2)
    sim["cogs"] = (sim["cogs"] * factor).round(2)
    sim["profit"] = (sim["sales"] - sim["cogs"]).round(2)
    sim["data_source"] = "Simulated"

    frames.append(sim)

final = pd.concat(frames, ignore_index=True)
final.to_csv(out, index=False)

print("Total rows:", final.shape[0], "Columns:", final.shape[1])
print(final.groupby(["country", "data_source"]).size())
print("Saved:", out)
