# Sales Prediction Using Python - OIBSIP Data Science Task 5

## Project Overview
This project implements a regression model to predict sales from advertising spend across TV, Radio, and Newspaper channels.

## Dataset
Advertising dataset with three predictor variables and one response variable:
- **TV**: Advertising budget for TV (in thousands of dollars)
- **Radio**: Advertising budget for Radio (in thousands of dollars)
- **Newspaper**: Advertising budget for Newspaper (in thousands of dollars)
- **Sales**: Sales volume (the target variable)

## Methodology
1. **Exploratory Data Analysis**: Correlation heatmap, scatter plots between each channel and sales
2. **Feature Analysis**: Identifying which advertising channel has the biggest impact
3. **Model Training**: Trained Linear Regression and Random Forest Regressor models
4. **Evaluation**: Models evaluated using MAE, RMSE, and R² scores
5. **Residual Analysis**: Plotting residuals to assess model fit

## Results
- **Linear Regression**: Baseline model capturing linear relationships
- **Random Forest Regressor**: Better performance capturing non-linear effects
- Key finding: TV advertising has the strongest impact on sales, followed by Radio, while Newspaper shows minimal effect

## Requirements
- Python 3.x
- numpy, pandas, matplotlib, seaborn
- scikit-learn

## How to Run
1. Install required packages: `pip install numpy pandas matplotlib seaborn scikit-learn`
2. Open the notebook: `jupyter notebook Sales_Prediction.ipynb`
3. Run all cells from top to bottom

## Key Findings
- TV has the biggest impact on sales among the three advertising channels
- Random Forest captures non-linear relationships better than Linear Regression
- Residual plots confirm model assumptions and identify systematic errors
- Advertising budget should prioritize TV for maximum sales impact

## Screenshots
![Correlation Heatmap](screenshots/heatmap.png)
![Feature Importance](screenshots/feature_importance.png)