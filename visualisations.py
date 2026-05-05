import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
from analysis_utils import employment_by_subject, salary_by_subject, trend_over_time

# ── Chart 1: Employment Rate by Subject ───────────────────────────────────────
fig, ax = plt.subplots(figsize=(10, 6))
fig.patch.set_facecolor("white")
ax.set_facecolor("#F4F6F8")

colours = ["#E8562A" if i < 3 else "#1A3C5E" for i in range(len(employment_by_subject))]
ax.barh(employment_by_subject["subject"], employment_by_subject["avg_employment_rate"],
        color=colours, height=0.65)

ax.xaxis.set_major_formatter(mtick.PercentFormatter(xmax=1.0, decimals=0))
ax.set_xlabel("Average Employment Rate (2018–2025)")
ax.set_title("UK Graduate Employment Rate by Subject", fontsize=14,
             fontweight="bold", color="#1C2B3A")
ax.invert_yaxis()
ax.grid(axis="x", color="#CBD2DA", linewidth=0.6, linestyle="--")
fig.text(0.12, 0.01, "Source: HESA Graduate Outcomes Survey (real data 2018–2023, projected 2024–2025)",
         fontsize=7, color="#6B7A8D")

plt.tight_layout()
plt.savefig("chart1_employment_by_subject.png", bbox_inches="tight", facecolor="white")
plt.show()
print("Chart 1 saved!")

# ── Chart 2: Median Salary by Subject ────────────────────────────────────────
fig, ax = plt.subplots(figsize=(10, 6))
fig.patch.set_facecolor("white")
ax.set_facecolor("#F4F6F8")

ax.barh(salary_by_subject["subject"], salary_by_subject["median_salary"],
        color="#1A3C5E", height=0.65)

ax.xaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f"£{x:,.0f}"))
ax.set_xlabel("Median Salary (2022/23)")
ax.set_title("UK Graduate Median Salary by Subject (2022/23)",
             fontsize=14, fontweight="bold", color="#1C2B3A")
ax.invert_yaxis()
ax.grid(axis="x", color="#CBD2DA", linewidth=0.6, linestyle="--")
fig.text(0.12, 0.01, "Source: HESA Graduate Outcomes Survey SB272 (July 2025)",
         fontsize=7, color="#6B7A8D")

plt.tight_layout()
plt.savefig("chart2_salary_by_subject.png", bbox_inches="tight", facecolor="white")
plt.show()
print("Chart 2 saved!")

# ── Chart 3: Employment Trend 2018–2025 ──────────────────────────────────────
fig, ax = plt.subplots(figsize=(10, 5))
fig.patch.set_facecolor("white")
ax.set_facecolor("#F4F6F8")

real = trend_over_time[trend_over_time["year"] <= "2022/23"]
projected = trend_over_time[trend_over_time["year"] >= "2022/23"]

ax.plot(real["year"], real["avg_employment_rate"],
        color="#1A3C5E", linewidth=2.5, marker="o",
        markersize=7, markerfacecolor="#E8562A", label="Real data")

ax.plot(projected["year"], projected["avg_employment_rate"],
        color="#1A3C5E", linewidth=2.5, marker="o",
        markersize=7, markerfacecolor="#E8562A", linestyle="--", label="Projected")

for _, row in trend_over_time.iterrows():
    ax.annotate(f"{row['avg_employment_rate']:.1%}",
                xy=(row["year"], row["avg_employment_rate"]),
                xytext=(0, 10), textcoords="offset points",
                ha="center", fontsize=8.5, color="#1C2B3A")

ax.set_xlabel("Graduation Year", fontsize=9, color="#6B7A8D")
ax.set_ylabel("Average Employment Rate", fontsize=9, color="#6B7A8D")
ax.set_title("UK Graduate Employment Rate Trend (2018–2025)",
             fontsize=14, fontweight="bold", color="#1C2B3A")
ax.yaxis.set_major_formatter(mtick.PercentFormatter(xmax=1.0, decimals=1))
ax.tick_params(labelsize=9, colors="#6B7A8D")
ax.grid(color="#CBD2DA", linewidth=0.6, linestyle="--")
ax.legend(fontsize=8)
fig.text(0.12, 0.01, "Source: HESA Graduate Outcomes Survey (real data 2018–2023, projected 2024–2025)",
         fontsize=7, color="#6B7A8D")

plt.tight_layout()
plt.savefig("chart3_employment_trend.png", bbox_inches="tight", facecolor="white")
plt.show()
print("Chart 3 saved!")