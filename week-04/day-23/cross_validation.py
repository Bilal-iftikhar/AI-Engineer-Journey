import pandas as pd

from sklearn.model_selection import train_test_split, cross_val_score, StratifiedKFold
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)

# Dataset
data = {
    'experience': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
    'performance': [35, 45, 50, 55, 60, 65, 70, 75, 80, 85, 95],
    'promoted': [0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1]
}

df = pd.DataFrame(data)

# Features
X = df[['experience', 'performance']]

# Target
y = df['promoted']
model = LogisticRegression()

cv_strategy = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

scores = cross_val_score(
    model,
    X,
    y,
    #cv=5,
    cv=cv_strategy,
    scoring="accuracy"
)
mean_val = (0.90 + 0.85 + 0.80 + 0.95 + 0.90) / 5
print("Fold Scores:", scores)
print("Average Accuracy:", scores.mean())
print("Manual Mean", mean_val)