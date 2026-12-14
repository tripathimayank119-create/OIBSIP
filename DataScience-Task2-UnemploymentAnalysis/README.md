# India Unemployment Analysis

## OIBSIP Data Science Task 2

Exploratory data analysis of unemployment trends in India, including year-wise changes,
the COVID-19 lockdown impact, state-wise comparisons and labour-market relationships.

## Objective

Analyse India's unemployment data to answer:

- How did the unemployment rate change year over year?
- What was the impact of the 2020 lockdown?
- Which states had the highest and lowest unemployment?
- How do unemployment, employment and labour participation relate?

## Dataset

- **Source:** CMIE-style unemployment data (bundled in `data/`)
- **Records:** 32 rows, 5 columns
- **Coverage:** national aggregate for 2019–2023 plus a 2019 state-level snapshot (27 states)
- **Columns:** State, Year, Estimated Unemployment Rate (%), Employed (millions),
  Labour Participation Rate (%)

## Tech Stack

Python · NumPy · pandas · matplotlib · seaborn · Jupyter Notebook

## Project Structure

```
DataScience-Task2-UnemploymentAnalysis/
├── data/
│   └── unemployment_india.csv
├── unemployment_analysis.ipynb   # Main notebook (executed, with outputs)
├── README.md
├── requirements.txt
└── screenshots/
    ├── unemployment_trend.png
    ├── employment_and_participation.png
    ├── lockdown_impact.png
    ├── statewise_unemployment.png
    ├── participation_vs_unemployment.png
    └── correlation_heatmap.png
```

## How to Run

```bash
pip install -r requirements.txt
jupyter notebook unemployment_analysis.ipynb
```

Run all cells from top to bottom.

## Methodology

1. **Data loading & EDA** — shape, dtypes, missing values, descriptive statistics.
2. **Split the series** — national aggregate (`State == "India"`) vs state-level rows.
3. **Trend analysis** — unemployment rate, employment and labour participation by year.
4. **Lockdown impact** — compare 2019 against 2020–2023.
5. **State-wise ranking** — highest and lowest unemployment states.
6. **Correlation analysis** — relationships among the numeric variables.

## Key Results

| Metric | Value |
|--------|-------|
| Records | 32 (5 columns) |
| Pre-lockdown average unemployment (2019) | 5.40% |
| Post-lockdown average unemployment (2020–2023) | 7.98% |
| Change | +2.58 percentage points |
| Highest unemployment state (2019) | Nagaland — 11.2% |
| Lowest unemployment state (2019) | Sikkim — 4.5% |

## Key Insights

- Unemployment rose sharply in **2020**, the lockdown year, and stayed elevated afterwards.
- The post-lockdown average is roughly **2.6 percentage points** above the pre-lockdown level.
- **Nagaland**, **Haryana** and **Goa** recorded the highest 2019 state unemployment rates.
- **Sikkim**, **Andhra Pradesh** and **Himachal Pradesh** recorded the lowest.
- Labour participation does not move in lockstep with unemployment, so state-specific policy
  responses are needed.

## Screenshots

| Unemployment trend | Lockdown impact |
|---|---|
| ![Trend](screenshots/unemployment_trend.png) | ![Lockdown](screenshots/lockdown_impact.png) |

| State-wise rates | Correlation heatmap |
|---|---|
| ![State-wise](screenshots/statewise_unemployment.png) | ![Correlation](screenshots/correlation_heatmap.png) |

## Author

**Mayank Tripathi**  
Track: Data Science  
Internship: Oasis Infobyte

## Hashtags

#oasisinfobyte #datascience #python #internship #unemployment #dataanalysis
