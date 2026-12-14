# Iris Flower Classification

## OIBSIP Data Science Task 1

Machine learning classification of iris flowers into **Setosa**, **Versicolor** and
**Virginica** species using sepal and petal measurements.

## Objective

Train and compare several classifiers that identify the species of an iris flower from four
physical measurements, then select and justify the best-performing model.

## Dataset

- **Source:** scikit-learn built-in Iris dataset
- **Samples:** 150 (balanced — 50 per species)
- **Features:** sepal length, sepal width, petal length, petal width (all in cm)
- **Target:** 3 species
- **Missing values:** none

The dataset is exported to `iris_dataset.csv` when the notebook runs.

## Tech Stack

Python · NumPy · pandas · matplotlib · seaborn · scikit-learn · Jupyter Notebook

## Project Structure

```
DataScience-Task1-IrisClassification/
├── iris_classification.ipynb   # Main notebook (executed, with outputs)
├── iris_dataset.csv            # Exported dataset
├── README.md
├── requirements.txt
└── screenshots/
    ├── class_distribution.png
    ├── pairplot.png
    ├── boxplots.png
    ├── heatmap.png
    ├── feature_importance.png
    ├── confusion_matrix_*.png
    └── model_comparison.png
```

## How to Run

```bash
pip install -r requirements.txt
jupyter notebook iris_classification.ipynb
```

Run all cells from top to bottom. Figures are also saved to `screenshots/`.

## Methodology

1. **EDA** — inspect shape, dtypes, missing values, summary statistics and class balance.
2. **Visualisation** — pairplot, box plots and correlation heatmap.
3. **Feature importance** — Random Forest ranking confirms petal features dominate.
4. **Split** — 80/20 stratified train/test split with feature standardisation.
5. **Modelling** — Logistic Regression, K-Nearest Neighbours, Decision Tree and Random Forest.
6. **Evaluation** — accuracy, precision, recall, F1-score and confusion matrices.
7. **Prediction demo** — classify a sample flower.

## Results

| Model | Accuracy | Precision | Recall | F1-Score |
|-------|----------|-----------|--------|----------|
| Logistic Regression | 0.9333 | 0.9333 | 0.9333 | 0.9333 |
| K-Nearest Neighbours | 0.9333 | 0.9444 | 0.9333 | 0.9327 |
| Decision Tree | 0.9333 | 0.9333 | 0.9333 | 0.9333 |
| Random Forest | 0.9000 | 0.9024 | 0.9000 | 0.8997 |

**Best model:** Logistic Regression — it ties for the highest accuracy and has the best
weighted F1-score. KNN and Decision Tree are effectively tied, and all four models clear
90% accuracy.

## Key Insights

- Petal length and petal width carry most of the classification signal; Setosa is linearly
  separable from the other two species.
- Standardised features and a balanced dataset keep KNN competitive.
- Random Forest feature importances provide a robust, model-agnostic view of feature value.

## Screenshots

| Pairplot | Boxplots |
|---|---|
| ![Pairplot](screenshots/pairplot.png) | ![Boxplots](screenshots/boxplots.png) |

| Correlation Heatmap | Model Comparison |
|---|---|
| ![Heatmap](screenshots/heatmap.png) | ![Model comparison](screenshots/model_comparison.png) |

## Author

**Mayank Tripathi**  
Track: Data Science  
Internship: Oasis Infobyte

## Hashtags

#oasisinfobyte #datascience #machinelearning #python #internship
