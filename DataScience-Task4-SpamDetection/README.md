# Email / SMS Spam Detection

## OIBSIP Data Science Task 4

NLP-based text classification that labels messages as **spam** or **ham** (normal).

## Objective

Build and compare text classifiers that detect spam messages using TF-IDF features, and
explain why **recall** is the most important metric for spam filtering.

## Dataset

A compact, balanced, self-contained spam/ham corpus (60 messages — 30 spam, 30 ham) is
embedded in the notebook so it runs offline. It is exported to `spam_messages.csv`.

| Column | Description |
|--------|-------------|
| `text` | Message content |
| `label` | `spam` or `ham` |

## Tech Stack

Python · NumPy · pandas · matplotlib · seaborn · scikit-learn · Jupyter Notebook

Text preprocessing uses regex cleaning and scikit-learn's built-in English stop words, so
no external corpus download is required.

## Project Structure

```
DataScience-Task4-SpamDetection/
├── Spam_Detection.ipynb   # Main notebook (executed, with outputs)
├── spam_messages.csv      # Generated dataset (output)
├── README.md
├── requirements.txt
└── screenshots/
    ├── class_distribution.png
    ├── confusion_matrix_naive_bayes.png
    ├── confusion_matrix_logistic_regression.png
    ├── model_comparison.png
    └── top_spam_tokens.png
```

## How to Run

```bash
pip install -r requirements.txt
jupyter notebook Spam_Detection.ipynb
```

Run all cells from top to bottom.

## Methodology

1. **Data exploration** — class balance and sample messages.
2. **Preprocessing** — lowercasing, punctuation removal, stop-word removal.
3. **Feature extraction** — TF-IDF with unigrams and bigrams.
4. **Split** — 75/25 stratified train/test split.
5. **Modelling** — Multinomial Naive Bayes and Logistic Regression.
6. **Evaluation** — accuracy, precision, recall, F1-score and confusion matrices.
7. **Interpretation** — top spam-indicating tokens from Naive Bayes.

## Results

| Model | Accuracy | Precision | Recall | F1-Score |
|-------|----------|-----------|--------|----------|
| Logistic Regression | 0.9333 | 1.0000 | 0.8571 | 0.9231 |
| Multinomial Naive Bayes | 0.8667 | 0.8571 | 0.8571 | 0.8571 |

**Best model:** Logistic Regression — highest accuracy and F1-score, with zero false
positives on the test set.

## Why Recall Matters

```
Recall = True Spam / (True Spam + Spam predicted as ham)
```

A missed spam message (false negative) can expose the user to scams and unwanted content.
False positives (ham flagged as spam) only cause minor inconvenience, so spam filters are
usually tuned to favour recall.

## Key Insights

- TF-IDF with n-grams gives strong performance even on a small corpus.
- Naive Bayes is an extremely fast baseline for high-dimensional text.
- Logistic Regression offers the best accuracy/F1 trade-off here, with interpretable weights.

## Screenshots

| Class distribution | Model comparison |
|---|---|
| ![Class distribution](screenshots/class_distribution.png) | ![Model comparison](screenshots/model_comparison.png) |

| Confusion matrix (Logistic Regression) | Top spam tokens |
|---|---|
| ![Confusion matrix](screenshots/confusion_matrix_logistic_regression.png) | ![Top tokens](screenshots/top_spam_tokens.png) |

## Author

**Mayank Tripathi**  
Track: Data Science  
Internship: Oasis Infobyte

## Hashtags

#oasisinfobyte #datascience #nlp #machinelearning #python #internship
