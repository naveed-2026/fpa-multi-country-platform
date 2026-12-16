import pandas as pd
import os

base = os.path.expanduser(r"~\Documents\FPA_Project")
clean = os.path.join(base, "data", "clean")
rep_dir = os.path.join(base, "reports")
os.makedirs(rep_dir, exist_ok=True)
out = os.path.join(rep_dir, "alerts.txt")

bva = pd.read_csv(os.path.join(clean, "budget_vs_actual.csv"))
fin = pd.read_csv(os.path.join(clean, "financial_with_simulated.csv"))
summ = pd.read_csv(os.path.join(clean, "budget_summary_country.csv"))

alerts = []

# 1. Country ka total sales budget se 10% se zyada neeche
for _, r in summ.iterrows():
    if r["variance_pct"] < -10:
        alerts.append(f"CRITICAL: {r['country']} total sales budget se {r['variance_pct']}% neeche")

# 2. Mahine jo budget se 10% se zyada neeche hain (country-wise count)
under = bva[bva["variance_pct"] < -10]
for c, n in under["country"].value_counts().items():
    alerts.append(f"WARNING: {c} ke {n} mahine budget se 10% se zyada neeche")

# 3. Negative profit wali rows (country-wise count)
neg = fin[fin["profit"] < 0]
for c, n in neg["country"].value_counts().items():
    alerts.append(f"WARNING: {c} mein {n} rows mein negative profit")

# 4. Mahine jinka sales average ke aadha se bhi kam hai
monthly = fin.groupby(["year", "month_number"])["sales"].sum()
low = monthly[monthly < monthly.mean() * 0.5]
for (y, m), v in low.items():
    alerts.append(f"INFO: {y}-{m:02d} ka sales bahut kam hai: {v:,.0f}")

if not alerts:
    alerts.append("No alerts")

with open(out, "w", encoding="utf-8") as f:
    f.write("\n".join(alerts))

print("\n".join(alerts))
print("\nSaved:", out)
