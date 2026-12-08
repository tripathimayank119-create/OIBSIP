# Email Spam Detection - OIBSIP Data Science Task 4

## Project Overview
This project implements a Machine Learning binary classifier to detect spam emails using Natural Language Processing (NLP) techniques and TF-IDF vectorization.

## Dataset
SMS Spam Collection dataset (or synthetic dataset if unavailable) containing:
- Text messages labeled as 'ham' (normal) or 'spam' (junk)
- 100+ messages for model training and evaluation

## Methodology
1. **Text Preprocessing**: Lowercasing, removing special characters, stopword removal
2. **Feature Extraction**: TF-IDF vectorization with unigrams and bigrams
3. **Model Training**: Trained Multinomial Naive Bayes and Logistic Regression classifiers
4. **Evaluation**: Models evaluated using accuracy, precision, recall, F1-score, and confusion matrix
5. **Analysis**: Examined why recall is critical for spam detection

## Results
- **Multinomial Naive Bayes**: Strong performance on high-dimensional text data
- **Logistic Regression**: Competitive performance with feature interpretability
- Key finding: High recall is essential to prevent spam emails from reaching the inbox

## Requirements
- Python 3.x
- numpy, pandas, matplotlib, seaborn
- scikit-learn, nltk

## How to Run
1. Install required packages: `pip install numpy pandas matplotlib seaborn scikit-learn nltk`
2. Open the notebook: `jupyter notebook Spam_Detection.ipynb`
3. Run all cells from top to bottom

## Key Findings
- Naive Bayes handles high-dimensional text features effectively
- Recall is critical for spam detection (missing spam = security risk)
- Precision-importance balances user experience (too many false positives = inconvenience)
- Top TF-IDF features reveal spam indicators (e.g., "free", "winner", "urgent")

## Screenshots
![Model Comparison](screenshots/model_comparison.png)
![Confusion Matrix](screenshots/confusion_matrix.png)