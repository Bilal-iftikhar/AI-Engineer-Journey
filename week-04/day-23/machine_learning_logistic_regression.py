import pandas as pd

from sklearn.model_selection import train_test_split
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

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Create model
# model = make_pipeline(
#     StandardScaler(),
#     LogisticRegression()
# )

# # Train model
# model.fit(X_train, y_train)

model = LogisticRegression()

model.fit(X_train, y_train)
prediction = model.predict(X_test)
print(prediction)

print("Total records:", len(df))
print("Training records:", len(X_train))
print("Testing records:", len(X_test))
print("Actual values:", y_test.tolist())
print("Predicted values:", prediction.tolist())

# new_employee = pd.DataFrame({
#     'experience': [13, 14, 15, 16, 17, 18],
#     'performance': [85, 45,66, 95, 25, 35]
# })

# result = model.predict(new_employee)

# print("Promotion Prediction:", result)

comparison = pd.DataFrame({
    "Actual": y_test.values,
    "Predicted": prediction
})

print(comparison)

accuracy = accuracy_score(y_test, prediction)

print("Model Accuracy:", accuracy * 100, "%")

cm = confusion_matrix(y_test, prediction)

print(cm)



print("Accuracy:", accuracy_score(y_test, prediction))

print("Precision:", precision_score(y_test, prediction))

print("Recall:", recall_score(y_test, prediction))

print("F1 Score:", f1_score(y_test, prediction))


from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt

cm = confusion_matrix(y_test, prediction)

print("Confusion Matrix:")
print(cm)

display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["Not Promoted", "Promoted"]
)

# display.plot()
# plt.show()

tn, fp, fn, tp = cm.ravel()

print("True Negative:", tn)
print("False Positive:", fp)
print("False Negative:", fn)
print("True Positive:", tp)