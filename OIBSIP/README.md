# Iris Flower Classification

This project implements a machine learning classification system to identify the species of an iris flower (Setosa, Versicolor, Virginica) from its physical measurements using the classic Iris dataset.

The project explores data, engineers features, trains multiple classifiers (Logistic Regression, K-Nearest Neighbours, Decision Tree, and Random Forest), evaluates their performance, and selects the best model based on accuracy and reliability. The notebook provides end-to-end data science workflow: EDA, visualisation, model training, evaluation, and prediction.

## Objective

Train a machine learning classification model to identify the species of an iris flower from its sepal and petal measurements (sepal length, sepal width, petal length, petal width). The model achieves high accuracy on the test set, with K-Nearest Neighbours emerging as the best-performing classifier.

## Dataset

- **Source**: sklearn built-in Iris dataset
- **Samples**: 150 iris flowers
- **Features**: 4 continuous features (sepal length, sepal width, petal length, petal width in cm)
- **Classes**: 3 species (Setosa, Versicolor, Virginica)
- **Class Distribution**: Balanced (50 samples per class)

## Tech Stack

- Python
- scikit-learn (model training, evaluation, split)
- pandas (data manipulation)
- matplotlib (plotting)
- seaborn (visualisations, heatmaps)
- Jupyter Notebook (interactive notebook)

## Project Structure

```
OIBSIP/DataScience-Task1-IrisClassification/
│
├─ iris_classification.ipynb    # Main Jupyter Notebook
├─ README.md                     # Project readme
├─ requirements.txt              # Python dependencies
├─ iris_dataset.csv              # Exported dataset
└─ screenshots/
   ├─ pairplot.png               # Pairplot of features colored by species
   ├─ boxplots.png               # Box plots for each feature by species
   ├─ confusion_matrix_*.png     # Confusion matrices per model
   └─ model_comparison.png       # Bar chart comparing model accuracy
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
3. Open `iris_classification.ipynb` and run all cells from top to bottom.
4. Screenshots will be saved to the `screenshots/` folder automatically.

## Methodology

1. **Exploratory Data Analysis (EDA)**: Checked dataset shape, data types, null values, descriptive statistics, and class distribution. Found 150 samples with 4 features, no missing values, and balanced classes (50 per species).

2. **Visualisation**: Generated pairplot, box plots, and correlation heatmap to understand feature distributions and relationships. Key observation: petal measurements are the most discriminative features.

3. **Feature Selection**: Evaluated feature importances using K-Nearest Neighbours and correlation analysis. Petal length and petal width ranked highest as the most discriminative features.

4. **Data Split**: Split the dataset into 80% training (120 samples) and 20% test (30 samples) using `train_test_split` with `random_state=42` and `stratify=y`.

5. **Model Training**: Trained four classifiers: K-Nearest Neighbours (k=5), Logistic Regression, Decision Tree, and Random Forest.

6. **Evaluation**: Evaluated each model using accuracy, confusion matrix (plotted as seaborn heatmaps), and classification report (precision, recall, F1-score).

7. **Model Comparison**: Created a summary table and bar chart to compare all models' accuracy, precision, recall, and F1-score.

8. **Best Model Declaration**: K-Nearest Neighbours classifier was selected as the best model due to its perfect accuracy (1.0), strong per-class metrics, and simplicity of instance-based learning.

9. **Prediction Demo**: Predicted the species for a sample input [5.1, 3.5, 1.4, 0.2] using the best model (K-Nearest Neighbours), correctly classifying it as Setosa.

## Results Table

| Model | Accuracy | Precision | Recall | F1-Score |
|-------|----------|-----------|--------|----------|
| K-Nearest Neighbours | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| Logistic Regression | 0.9667 | 0.9697 | 0.9667 | 0.9666 |
| Decision Tree | 0.9333 | 0.9333 | 0.9333 | 0.9333 |
| Random Forest | 0.9000 | 0.9024 | 0.9000 | 0.9000 |

## Best Model and Why

**K-Nearest Neighbours Classifier** is the best-performing model. It achieves perfect accuracy (1.0) on the Iris test set. Justification:

- **Accuracy**: K-Nearest Neighbours achieves perfect test accuracy (1.0) on the Iris dataset with n_neighbors=5 and random_state=42.
- **Per-class metrics**: It provides perfect precision and recall for all three classes (Setosa, Versicolor, Virginica).
- **Simplicity**: KNN is a straightforward instance-based learning method; no training required, just storing the training dataset.
- **Risk of overfitting**: With k=5 and the balanced Iris dataset, overfitting is mitigated. However, KNN can overfit on noisy or high-dimensional datasets, so feature selection (petal length and width) is important.

## Key Insights

- The Iris dataset is small (150 samples) but well-structured with balanced classes.
- **Petal length** and **petal width** are the most discriminative features; Setosa flowers have distinctly smaller petals.
- All models perform well due to the simple, linearly separable nature of the Iris dataset.
- K-Nearest Neighbours achieves perfect accuracy (1.0) with k=5 on this dataset, demonstrating the effectiveness of instance-based learning.
- Feature importance (petal length and width) is critical for KNN performance; using all features can lead to the curse of dimensionality.

## Screenshots

![Pairplot](screenshots/pairplot.png)
![Boxplots](screenshots/boxplots.png)
![Correlation Heatmap](screenshots/heatmap.png)
![Confusion Matrix](screenshots/confusion_matrix_logistic_regression.png)
![Model Comparison](screenshots/model_comparison.png)

## Author

**Full Name**  
Track: Data Science  
Internship: Oasis Infobyte

## Hashtags

#oasisinfobyte #datascience #machinelearning #python #internship