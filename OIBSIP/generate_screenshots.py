import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import os

# Create output directory for screenshots
os.makedirs('screenshots', exist_ok=True)

# Load the Iris dataset
iris = load_iris()
# Build a DataFrame with features + target column
df = pd.DataFrame(data=np.column_stack((iris.data, iris.target)),
                  columns=list(iris.feature_names) + ['target'])

# Separate features (X) and target (y)
X = df[iris.feature_names]
y = df['target']

# Split into training & testing sets (80% train, 20% test)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Define multiple models to compare
models = {
    'Logistic Regression': LogisticRegression(random_state=42, max_iter=200),
    'K-Nearest Neighbours': KNeighborsClassifier(n_neighbors=5),
    'Decision Tree': DecisionTreeClassifier(random_state=42),
    'Random Forest': RandomForestClassifier(random_state=42)
}

results = []

# Train & evaluate each model
for name, model in models.items():
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    cm = confusion_matrix(y_test, y_pred)

    # Use a safe filename (lowercase, underscores instead of spaces)
    safe_name = name.lower().replace(' ', '_')
    plt.figure(figsize=(6, 5))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
                xticklabels=iris.target_names,
                yticklabels=iris.target_names)
    plt.title(f'Confusion Matrix: {name}')
    plt.ylabel('True Label')
    plt.xlabel('Predicted Label')
    plt.savefig(f'screenshots/confusion_matrix_{safe_name}.png', bbox_inches='tight')
    plt.close()

    # Store classification report metrics
    report = classification_report(y_test, y_pred, target_names=iris.target_names, output_dict=True)
    results.append({
        'model': name,
        'accuracy': acc,
        'precision': report['weighted avg']['precision'],
        'recall': report['weighted avg']['recall'],
        'f1': report['weighted avg']['f1-score'],
    })

    print(f'{name}: Accuracy={acc:.4f}')

# Create comparison table & visualization
results_df = pd.DataFrame(results).sort_values('accuracy', ascending=False)

plt.figure(figsize=(10, 6))
sns.barplot(x='model', y='accuracy', data=results_df, palette='viridis')
plt.title('Model Comparison: Accuracy')
plt.ylim(0, 1)
plt.savefig('screenshots/model_comparison.png', bbox_inches='tight')
plt.close()
print('Model comparison chart saved')

print('\nResults Summary:')
print(results_df[['model', 'accuracy', 'precision', 'recall', 'f1']])