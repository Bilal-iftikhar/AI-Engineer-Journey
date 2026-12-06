import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

employees = {
    "id": range(1, 11),
    # "id": [1, 2, 3, 4, 5, 6, 7, 8, 10, 10],
    "name": [
        "Ali", "Ahmed", "Sara", "Bilal", "Usman",
        "Ayesha", "Hamza", "Zara", "Hassan", "Fatima"
    ],
    "department": [
        "IT", "HR", "IT", "Finance", "HR",
        "IT", "Finance", "HR", "IT", "Finance"
    ],
    "salary": [
        50000, 60000, 75000, 85000, 55000,
        90000, 70000, 62000, 78000, 82000
    ],
    "experience": [2, 4, 5, 7, 3, 8, 6, 4, 6, 7],
    "performance_score": [65, 72, 85, 88, 70, 95, 80, 75, 90, 86]
}

df = pd.DataFrame(employees)

# Calculate average salary for each department.
result = df.groupby('department')['salary'].mean()
print(result)

# Calculate maximum salary for each department.
result = df.groupby('department')['salary'].max()
print(result)

# Calculate minimum salary for each department.
result = df.groupby('department')['salary'].min()
print(result)

# Count employees in each department.
result = df.groupby('department').size()
print(result)

# Calculate average experience for each department.
result = df.groupby('department')['experience'].mean()
print(result)

# Calculate total salary expenditure for each department.
result = df.groupby('department')['salary'].sum()
print(result)

# Display department-wise salary statistics (mean, min, max, count).
result = df.groupby('department')['salary'].agg(
    [ 'mean', 'min','max', 'size' ]
)
print(result)