# Sales Prediction Using Python

## OIBSIP Data Science Task 5

Regression modelling to predict product sales from advertising budgets across TV, Radio and
Newspaper channels.

## Objective

Predict sales from advertising spend and identify which channel drives sales the most, then
select the best regression model.

## Dataset

A reproducible, realistic synthetic advertising dataset (200 rows) is generated in the
notebook following the classic Advertising relationships, so the project runs anywhere
without downloads. It is exported to `advertising.csv`.

| Column | Description |
|--------|-------------|
| `TV` | TV advertising budget |
| `Radio` | Radio advertising budget |
| `Newspaper` | Newspaper advertising budget |
| `Sales` | Sales volume (target) |

## Tech Stack

Python · NumPy · pandas · matplotlib · seaborn · scikit-learn · Jupyter Notebook

## Project Structure

```
DataScience-Task5-SalesPrediction/
├── Sales_Prediction.ipynb   # Main notebook (executed, with outputs)
├── advertising.csv          # Generated dataset (output)
├── README.md
├── requirements.txt
└── screenshots/
    ├── channel_vs_sales.png
    ├── heatmap.png
    ├── channel_correlation.png
    ├── model_comparison.png
    ├── actual_vs_predicted.png
    ├── feature_importance.png
    └── residuals.png
```

## How to Run

```bash
pip install -r requirements.txt
jupyter notebook Sales_Prediction.ipynb
```

Run all cells from top to bottom.

## Methodology

1. **Data generation** — reproducible dataset with realistic channel effects.
2. **EDA** — scatter plots with regression lines and a correlation heatmap.
3. **Feature analysis** — correlation of each channel with sales.
4. **Split** — 80/20 train/test split.
5. **Modelling** — Linear Regression and Random Forest Regressor.
6. **Evaluation** — MAE, RMSE, R², actual-vs-predicted and residual plots.
7. **Feature importance** — Random Forest importances.

## Results

| Model | MAE | RMSE | R² |
|-------|-----|------|-----|
| Linear Regression | 0.98 | 1.19 | 0.9391 |
| Random Forest | 1.38 | 1.67 | 0.8800 |

**Best model:** Linear Regression (R² ≈ 0.94). The advertising relationship is close to
linear, so it generalises better than Random Forest on this data.

## Channel Correlations with Sales

| Channel | Correlation |
|---------|-------------|
| TV | 0.78 |
| Radio | 0.55 |
| Newspaper | 0.07 |

## Key Insights

- **TV advertising** has the strongest impact on sales, followed by **Radio**.
- **Newspaper** spend shows essentially no relationship with sales.
- Random Forest feature importances agree: TV ≈ 0.64, Radio ≈ 0.33, Newspaper ≈ 0.03.
- Budget allocation should prioritise TV and Radio campaigns.

## Screenshots

| Channel vs sales | Feature importance |
|---|---|
| ![Channels](screenshots/channel_vs_sales.png) | ![Importance](screenshots/feature_importance.png) |

| Actual vs predicted | Residual analysis |
|---|---|
| ![Actual vs predicted](screenshots/actual_vs_predicted.png) | ![Residuals](screenshots/residuals.png) |

## Author

**Mayank Tripathi**  
Track: Data Science  
Internship: Oasis Infobyte

## Hashtags

#oasisinfobyte #datascience #machinelearning #python #internship #regression
