import pandas as pd
from data_loader import df

# Remove duplicates
df = df.drop_duplicates()
df = df[df["year"] != "2017/18"]

# Fix the year column
df["year"] = df["year"].astype(str)

# Remove rows missing key fields
df = df.dropna(subset=["year", "subject", "employment_rate", "median_salary"])

# Cap salary outliers using IQR method
q1 = df["median_salary"].quantile(0.25)
q3 = df["median_salary"].quantile(0.75)
iqr = q3 - q1
lower = q1 - 3 * iqr
upper = q3 + 3 * iqr
df["median_salary"] = df["median_salary"].clip(lower, upper)

# Make sure rates are between 0 and 1
for col in ["employment_rate", "full_time_employment_rate", "unemployment_rate", "further_study_rate"]:
    df[col] = df[col].clip(0, 1)

print(f"Rows after cleaning: {len(df)}")
print(f"Years covered: {sorted(df['year'].unique())}")
print(f"Subjects covered: {df['subject'].nunique()}")
print(f"Salary range: £{df['median_salary'].min():,.0f} to £{df['median_salary'].max():,.0f}")