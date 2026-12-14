# OIBSIP — Oasis Infobyte Data Science Internship

This repository contains my completed tasks for the **Oasis Infobyte Data Science
Internship (OIBSIP)**. Each task lives in its own folder using the
`TrackName-TaskN-ProjectName` naming convention and includes the full source notebook,
README, dependencies and screenshots/outputs.

## 📋 Tasks

| # | Task | Project | Notebook | Key Result |
|---|------|---------|----------|------------|
| 1 | [Iris Flower Classification](DataScience-Task1-IrisClassification) | `DataScience-Task1-IrisClassification` | [iris_classification.ipynb](DataScience-Task1-IrisClassification/iris_classification.ipynb) | Logistic Regression — 93.3% accuracy |
| 2 | [Unemployment Analysis](DataScience-Task2-UnemploymentAnalysis) | `DataScience-Task2-UnemploymentAnalysis` | [unemployment_analysis.ipynb](DataScience-Task2-UnemploymentAnalysis/unemployment_analysis.ipynb) | Post-lockdown unemployment +2.58 pts |
| 3 | [Car Price Prediction](DataScience-Task3-CarPricePrediction) | `DataScience-Task3-CarPricePrediction` | [Car_Price_Prediction.ipynb](DataScience-Task3-CarPricePrediction/Car_Price_Prediction.ipynb) | Linear Regression — R² 0.9685 |
| 4 | [Spam Detection](DataScience-Task4-SpamDetection) | `DataScience-Task4-SpamDetection` | [Spam_Detection.ipynb](DataScience-Task4-SpamDetection/Spam_Detection.ipynb) | Logistic Regression — F1 0.9231 |
| 5 | [Sales Prediction](DataScience-Task5-SalesPrediction) | `DataScience-Task5-SalesPrediction` | [Sales_Prediction.ipynb](DataScience-Task5-SalesPrediction/Sales_Prediction.ipynb) | Linear Regression — R² 0.9391 |

## 📁 Repository Structure

```
OIBSIP/
├── DataScience-Task1-IrisClassification/
│   ├── iris_classification.ipynb
│   ├── iris_dataset.csv
│   ├── README.md
│   ├── requirements.txt
│   └── screenshots/
├── DataScience-Task2-UnemploymentAnalysis/
│   ├── data/unemployment_india.csv
│   ├── unemployment_analysis.ipynb
│   ├── README.md
│   ├── requirements.txt
│   └── screenshots/
├── DataScience-Task3-CarPricePrediction/
│   ├── Car_Price_Prediction.ipynb
│   ├── car_prices.csv
│   ├── README.md
│   ├── requirements.txt
│   └── screenshots/
├── DataScience-Task4-SpamDetection/
│   ├── Spam_Detection.ipynb
│   ├── spam_messages.csv
│   ├── README.md
│   ├── requirements.txt
│   └── screenshots/
├── DataScience-Task5-SalesPrediction/
│   ├── Sales_Prediction.ipynb
│   ├── advertising.csv
│   ├── README.md
│   ├── requirements.txt
│   └── screenshots/
├── .gitignore
└── README.md
```

## 🚀 How to Run Any Task

```bash
# 1. Enter a task folder
cd DataScience-Task1-IrisClassification

# 2. Install dependencies
pip install -r requirements.txt

# 3. Launch Jupyter and run all cells
jupyter notebook
```

Every notebook is already executed, so outputs and plots are visible directly on GitHub
without running anything.

## 🛠️ Common Tech Stack

- **Language:** Python 3
- **Data:** NumPy, pandas
- **Visualisation:** matplotlib, seaborn
- **ML / NLP:** scikit-learn
- **Environment:** Jupyter Notebook

## 🎯 Task Summaries

### Task 1 — Iris Flower Classification
Train classifiers to identify iris species from sepal/petal measurements. Compares Logistic
Regression, KNN, Decision Tree and Random Forest on the balanced 150-sample dataset.

### Task 2 — India Unemployment Analysis
Exploratory analysis of national and state-level unemployment data, including the COVID-19
lockdown impact and state rankings.

### Task 3 — Car Price Prediction
Regression on a reproducible synthetic used-car dataset; compares Linear Regression and
Random Forest, and ranks price drivers.

### Task 4 — Spam Detection
TF-IDF text classification of spam vs ham messages, comparing Multinomial Naive Bayes and
Logistic Regression, with an emphasis on recall.

### Task 5 — Sales Prediction
Regression of sales on TV, Radio and Newspaper advertising budgets, identifying which
channel drives sales the most.

## 👤 Author

**Mayank Tripathi**  
Track: Data Science  
Internship: Oasis Infobyte

## 🏷️ Hashtags

`#oasisinfobyte` `#datascience` `#machinelearning` `#python` `#internship`
