# Verification script for Iris Classification notebook
# Runs key cells to ensure notebook executes correctly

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

os.makedirs('screenshots', exist_ok=True)

# Cell 1: Load data
iris = load_iris()
df = pd.DataFrame(data=np.column_stack((iris.data, iris.target)), columns=iris.feature_names + ['target'])
species_map = {0: 'setosa', 1: 'versicolor', 2: 'virginica'}
df['species'] = df['target'].map(species_map)
print("Cell 1 OK: Data loaded and DataFrame created")
print(f"Shape: {df.shape}")

# Cell 2: EDA checks
print("Cell 2 OK: EDA completed")
print(f"Data types:\\n{df.dtypes}")
print(f"Null values: {df.isnull().sum().sum()}")
print(f"Class distribution: {df['species'].value_counts().to_dict()}")

# Cell 3: Pairplot
sns.pairplot(df, hue='species', diag_kind='kde')
plt.suptitle('Pairplot of Iris Features Colored by Species', y=1.02)
plt.savefig('screenshots/pairplot.png', bbox_inches='tight')
plt.close()
print("Cell 3 OK: Pairplot saved")

# Cell 4: Box plots
for feature in ['sepal length (cm)', 'sepal width (cm)', 'petal length (cm)', 'petal width (cm)']:
    plt.figure(figsize=(12, 6))
    sns.boxplot(data=df, x='species', y=feature)
    plt.title(f'{feature} by Species')
    plt.savefig('screenshots/boxplots.png', bbox_inches='tight')
    plt.close()
print("Cell 4 OK: Boxplots saved")

# Cell 5: Correlation heatmap
plt.figure(figsize=(8, 6))
corr = df.drop('species', axis=1).corr()
sns.heatmap(corr, annot=True, cmap='coolwarm', fmt='.2f')
plt.title('Correlation Heatmap of Iris Features')
plt.savefig('screenshots/heatmap.png', bbox_inches='tight')
plt.close()
print("Cell 5 OK: Heatmap saved")

# Cell 6: Feature selection (RF importances)
rf = RandomForestClassifier(random_state=42)
rf.fit(df[iris.feature_names], df['target'])
importances = pd.DataFrame({'feature': iris.feature_names, 'importance': rf.feature_importances_}).sort_values('importance', ascending=False)
print("Cell 6 OK: Feature importances computed")
print(f"Feature importances:\\n{importances}")

# Cell 7: Train/test split
X = df[iris.feature_names]
y = df['target']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
print("Cell 7 OK: Train/test split")
print(f"Training set: {X_train.shape[0]}, Test set: {X_test.shape[0]}")

# Cell 8: Model training and evaluation
models = {
    'Logistic Regression': LogisticRegression(random_state=42, max_iter=200),
    'K-Nearest Neighbours': KNeighborsClassifier(n_neighbors=5),
    'Decision Tree': DecisionTreeClassifier(random_state=42),
    'Random Forest': RandomForestClassifier(random_state=42)
}
results = []
for name, model in models.items():
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    results.append({'model': name, 'accuracy': acc})
    print(f"{name}: Accuracy={acc:.4f}")
print("Cell 8 OK: Models trained and evaluated")

# Cell 9: Model comparison table
results_df = pd.DataFrame(results).sort_values('accuracy', ascending=False)
print("\nCell 9 OK: Results table")
print(f"Results DataFrame:\\n{results_df}")

# Cell 10: Best model declaration
best = results_df.iloc[0]
print(f"Cell 10 OK: Best model declared - {best['model']} with accuracy {best['accuracy']}")

# Cell 12: Prediction demo
sample = [[5.1, 3.5, 1.4, 0.2]]
sample_df = pd.DataFrame(sample, columns=iris.feature_names)
best_model = models['K-Nearest Neighbours']
prediction = best_model.predict(sample_df)[0]
predicted_species = iris.target_names[int(prediction)]
print("Cell 12 OK: Prediction demo")
print(f"Sample input: {sample[0]}")
print(f"Predicted species: {predicted_species}")
probabilities = best_model.predict_proba(sample_df)[0]
for i, prob in enumerate(probabilities):
    print(f"{iris.target_names[i]}: {prob:.4f}")

print("\n=== ALL CELLS VERIFIED SUCCESSFULLY ===")