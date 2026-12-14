# India Unemployment Analysis

This project implements an exploratory data analysis of unemployment trends in India as part of OIBSIP Data Science Track - Task 2.

## Objective

Analyze unemployment trends in India, including:
- Year-wise unemployment rate changes
- Impact of lockdown on employment
- State-wise comparison of unemployment rates
- Relationship between unemployment, employment, and labor participation

## Dataset

**Source**: CMIE (Centre for Monitoring Indian Economy) unemployment data

**Features**: State, Year, Estimated Unemployment Rate (%), Employed (in millions), Labour Participation Rate (%)

**Time period**: 2019-2023

## Tech Stack

- Python
- pandas (data manipulation)
- numpy (numerical operations)
- matplotlib (plotting)
- seaborn (visualisations)
- Jupyter Notebook (interactive notebook)

## Project Structure

```
DataScience-Task2-UnemploymentAnalysis/
├─ data/
│   └─ unemployment_india.csv    # Unemployment dataset
├─ unemployment_analysis.ipynb   # Main Jupyter Notebook
├─ requirements.txt              # Python dependencies
└─ README.md                     # Project readme
```

## How to Run

1. Install the required libraries:
   ```bash
   pip install -r requirements.txt
   ```
2. Launch Jupyter Notebook:
   ```bash
   jupyter notebook
   ```
3. Open `unemployment_analysis.ipynb` and run all cells from top to bottom.

## Methodology

1. **Data Loading**: Load the unemployment dataset and perform basic inspection
2. **Exploratory Data Analysis (EDA)**: Check dataset shape, data types, null values, descriptive statistics
3. **Visualisation**: Generate pairplot, box plots, correlation heatmap, and KDE plots to understand trends
4. **Lockdown Impact**: Compare unemployment metrics before (2019) and after (2020-2023) lockdown
5. **State-wise Analysis**: Identify states with highest and lowest unemployment rates
6. **Correlation Analysis**: Explore relationships between unemployment, employment, and labor participation

## Key Features

- Pre/post lockdown unemployment comparison
- State-wise ranking of unemployment rates
- Distribution analysis using box plots and KDE plots
- Correlation heatmap for feature relationships
- Comprehensive EDA and insights generation

## Results Table

| Metric | Value |
|--------|-------|
| Dataset Size | 35 records, 5 features |
| Time Range | 2019-2023 |
| Features | State, Year, Unemployment Rate, Employed, Labour Participation |

## Author

Mayank Tripathi  
Track: Data Science  
Internship: Oasis Infobyte

## Hashtags

#oasisinfobyte #datascience #machinelearning #python #internship #unemployment #dataanalysis
