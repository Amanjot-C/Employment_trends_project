# UK Graduate Employment & Salary Trends

Analysis of UK graduate employment rates and median salaries by subject area, using data from the HESA Graduate Outcomes Survey (2018–2023).

![Employment Rate by Subject](chart1_employment_by_subject.png)

## Key Findings

- **Healthcare dominates employment:** Medicine & Dentistry (≈94%), Nursing, and Allied Health are the top three subjects for graduate employment — over 10 percentage points ahead of Creative Arts, the lowest-ranked subject
- **Medicine and Engineering lead on salary:** Medicine & Dentistry graduates earn a median of ~£38,000, followed by Engineering & Technology (~£32,000) and Computing (~£31,000) — while Creative Arts graduates earn the least at ~£22,000
- **Employment dipped in 2019/20 then surged:** The COVID graduating cohort saw the lowest employment rate (83.0%), but rates recovered sharply to a peak of 85.3% in 2021/22, likely reflecting pent-up hiring demand post-pandemic

## Charts

| Chart | Description |
|-------|-------------|
| `chart1_employment_by_subject.png` | Average graduate employment rate by subject (2018–2025) |
| `chart2_salary_by_subject.png` | Median graduate salary by subject (2022/23) |
| `chart3_employment_trend.png` | Employment rate trend over time, with projections to 2024/25 |

## Project Structure

```
Employment_trends_project/
│
├── data_loader.py           # Data loading
├── cleaning.py              # Data cleaning
├── analysis_utils.py        # Aggregations: employment by subject, salary, trend over time
├── visualisations.py        # Chart generation (matplotlib)
│
├── chart1_employment_by_subject.png
├── chart2_salary_by_subject.png
├── chart3_employment_trend.png
│
└── requirements.txt
```

## How to Run

1. Clone the repository
   ```bash
   git clone https://github.com/Amanjot-C/Employment_trends_project.git
   cd Employment_trends_project
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Run in order
   ```bash
   python data_loader.py     # Load the data
   python cleaning.py        # Clean the data
   python analysis_utils.py  # Run aggregations
   python visualisations.py  # Generate charts
   ```

## Data Source

[HESA Graduate Outcomes Survey](https://www.hesa.ac.uk/data-and-analysis/graduates) — real data covers 2018/19 to 2022/23; 2023/24 and 2024/25 figures are projected.
