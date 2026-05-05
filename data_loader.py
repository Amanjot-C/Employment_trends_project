import pandas as pd

df = pd.read_csv("hesa_graduate_outcomes_2018_2025.csv")

print(df.head(10))
print(f"Rows: {len(df)}")
print(f"Columns: {list(df.columns)}")