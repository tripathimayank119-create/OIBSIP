# Car Price Prediction

## OIBSIP Data Science Task 3

Regression modelling to predict the selling price of used cars from vehicle attributes.

## Objective

Train and compare regression models that estimate a used car's selling price from its age,
mileage, engine size, brand and fuel type, then identify the best model and the strongest
price drivers.

## Dataset

A reproducible, realistic synthetic dataset (250 rows) is generated in the notebook so the
project runs anywhere without downloads. It is exported to `car_prices.csv`.

| Column | Description |
|--------|-------------|
| `Car Age (years)` | Age of the vehicle |
| `Mileage` | Distance driven |
| `Engine Size` | Engine displacement |
| `Brand` | Toyota, Honda, Ford, BMW, Mercedes |
| `Fuel Type` | Petrol, Diesel, Electric |
| `Selling Price` | Target variable |

## Tech Stack

Python · NumPy · pandas · matplotlib · seaborn · scikit-learn · Jupyter Notebook

## Project Structure

```
DataScience-Task3-CarPricePrediction/
├── Car_Price_Prediction.ipynb   # Main notebook (executed, with outputs)
├── car_prices.csv               # Generated dataset (output)
├── README.md
├── requirements.txt
└── screenshots/
    ├── feature_distributions.png
    ├── price_by_category.png
    ├── heatmap.png
    ├── model_comparison.png
    ├── actual_vs_predicted.png
    └── feature_importance.png
```

## How to Run

```bash
pip install -r requirements.txt
jupyter notebook Car_Price_Prediction.ipynb
```

Run all cells from top to bottom.

## Methodology

1. **Data generation** — reproducible synthetic dataset with realistic price dependencies.
2. **EDA** — feature distributions, price by brand and fuel type.
3. **Feature engineering** — one-hot encoding of categorical variables.
4. **Split** — 80/20 train/test split.
5. **Modelling** — Linear Regression and Random Forest Regressor.
6. **Evaluation** — MAE, RMSE and R², plus actual-vs-predicted plots.
7. **Feature importance** — Random Forest importances.

## Results

| Model | MAE | RMSE | R² |
|-------|-----|------|-----|
| Linear Regression | 1,346.02 | 1,632.24 | 0.9685 |
| Random Forest | 2,865.06 | 3,444.88 | 0.8599 |

**Best model:** Linear Regression (R² ≈ 0.97). The synthetic price relationship is largely
linear, so Linear Regression generalises better than the higher-variance Random Forest here.

## Key Insights

- **Car age** is the strongest price driver (importance ≈ 0.48), followed by **mileage**
  (≈ 0.22) and **engine size** (≈ 0.17).
- Brand and fuel type add a smaller but meaningful premium/discount.
- The model can be extended with service history, location and accident records.

## Screenshots

| Feature distributions | Feature importance |
|---|---|
| ![Distributions](screenshots/feature_distributions.png) | ![Importance](screenshots/feature_importance.png) |

| Actual vs predicted | Model comparison |
|---|---|
| ![Actual vs predicted](screenshots/actual_vs_predicted.png) | ![Model comparison](screenshots/model_comparison.png) |

## Author

**Mayank Tripathi**  
Track: Data Science  
Internship: Oasis Infobyte

## Hashtags

#oasisinfobyte #datascience #machinelearning #python #internship #regression
