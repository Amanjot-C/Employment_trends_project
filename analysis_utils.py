import pandas as pd
from cleaning import df

# Employment rate by subject (averaged across all years)
employment_by_subject = (
    df.groupby("subject")
    .agg(avg_employment_rate=("employment_rate", "mean"),
         avg_salary=("median_salary", "mean"))
    .reset_index()
    .sort_values("avg_employment_rate", ascending=False)
)

# Salary by subject (latest year only - 2022/23)
salary_by_subject = (
    df[df["year"] == "2022/23"]
    .groupby("subject")
    .agg(median_salary=("median_salary", "mean"))
    .reset_index()
    .sort_values("median_salary", ascending=False)
)

# Employment trend over time (averaged across all subjects)
trend_over_time = (
    df.groupby("year")
    .agg(avg_employment_rate=("employment_rate", "mean"),
         avg_salary=("median_salary", "mean"))
    .reset_index()
    .sort_values("year")
)

print("Employment by subject:")
print(employment_by_subject.to_string())
print("\nTrend over time:")
print(trend_over_time.to_string())