import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

employees = {
    # "id": range(1, 11),
    "id": [1, 2, 3, 4, 5, 6, 7, 8, 10, 10],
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

# Calculate the percentage of missing values in each column.
df.isnull().mean()*100

# Check whether the dataset contains any duplicate employee IDs.
print(df['id'].duplicated().sum())

# Display all rows where salary is greater than 60,000.
print(df[df['salary'] > 60000])

# Find the number of unique departments.
print(df['department'].nunique())

# Display all unique department names.
print(df['department'].unique())