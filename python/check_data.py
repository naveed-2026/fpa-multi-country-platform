import pandas as pd
import os

path = os.path.expanduser(r"~\Documents\FPA_Project\data\raw\financial_sample.csv")
df = pd.read_csv(path)

print("Rows:", len(df))
print("Columns:", len(df.columns))
print(df.columns.tolist())
print(df.isnull().sum())
print("Duplicate rows:", df.duplicated().sum())
print(df["Country"].value_counts())
