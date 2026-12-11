import pandas as pd
import os

base = os.path.expanduser(r"~\Documents\FPA_Project")
src = os.path.join(base, "data", "raw", "financial_sample.csv")
out = os.path.join(base, "data", "clean", "financial_clean.csv")

df = pd.read_csv(src)

# 1. Column names saaf karein
df.columns = (df.columns.str.strip()
                        .str.lower()
                        .str.replace(" ", "_"))

# 2. Text values saaf karein
for col in ["segment", "country", "product", "discount_band", "month_name"]:
    df[col] = df[col].astype(str).str.strip()

df["country"] = df["country"].replace({"United States of America": "United States"})

# 3. Money columns se $ , ( ) hata kar number banayein
money_cols = ["manufacturing_price", "sale_price", "gross_sales",
              "discounts", "sales", "cogs", "profit"]
for col in money_cols:
    df[col] = (df[col].astype(str)
                      .str.replace(r"[\$,\s]", "", regex=True)
                      .str.replace(r"^\((.*)\)$", r"-\1", regex=True))
    df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

# 4. Date ko date format mein badlein
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# 5. Data source label
df["data_source"] = "Imported"

# 6. Clean file save karein
os.makedirs(os.path.dirname(out), exist_ok=True)
df.to_csv(out, index=False)

print("Clean rows:", len(df))
print(df.dtypes)
print(df[["country", "sales", "profit"]].head())
print("Saved:", out)
