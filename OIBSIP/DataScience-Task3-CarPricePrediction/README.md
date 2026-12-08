# Car Price Prediction - OIBSIP Data Science Task 3

## Project Overview
This project implements a Machine Learning regression model to predict used car selling prices based on vehicle features like car age, mileage, engine size, brand, and fuel type.

## Dataset
Synthetic car pricing dataset with 100 samples featuring:
- Car Age (years)
- Mileage
- Engine Size
- Brand (Toyota, Honda, Ford, BMW, Mercedes)
- Fuel Type (Petrol, Diesel, Electric)
- Selling Price (target)

## Methodology
1. **Data Generation**: Synthetic dataset with realistic price dependencies on features
2. **Feature Engineering**: Encoding categorical variables (Brand, Fuel Type)
3. **Model Training**: Trained Linear Regression and Random Forest Regressor models
4. **Evaluation**: Models evaluated using MAE, RMSE, and R² scores
5. **Feature Importance**: Random Forest feature importances identified key predictors

## Results
- **Linear Regression**: Baseline model with R² score
- **Random Forest**: Superior performance capturing non-linear relationships
- Key finding: Car age and mileage are the most important features affecting resale value

## Requirements
- Python 3.x
- numpy, pandas, matplotlib, seaborn
- scikit-learn

## How to Run
1. Install required packages: `pip install numpy pandas matplotlib seaborn scikit-learn`
2. Open the notebook: `jupyter notebook Car_Price_Prediction.ipynb`
3. Run all cells from top to bottom

## Key Findings
- Random Forest regressor outperforms Linear Regression in capturing non-linear relationships
- Car age and mileage are the most discriminative features for price prediction
- Brand and engine size also significantly impact resale value

## Screenshots
![Feature Importance](screenshots/feature_importance.png)
![Model Comparison](screenshots/model_comparison.png)