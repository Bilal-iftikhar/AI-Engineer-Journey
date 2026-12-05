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

# Find the department with the highest average salary.
result = df.groupby('department')['salary'].mean().idxmax()
print("department with the highest average salary: ",result)

# Find the department with the highest total salary expenditure.
result = df.groupby('department')['salary'].sum().idxmax()
print("department with the highest total salary expenditure: ", result)

# Find the department with the most employees.
result = df.groupby('department')['salary'].size().idxmax()
print("department with the most employees: ", result)

# Calculate average salary and average experience together for each department.
result = df.groupby('department').agg(
    {'salary':'mean', 'experience':'mean'}
)
print(result)

# Filter departments where average salary is greater than 60,000.
result = df.groupby('department').filter(
    lambda x: x['salary'].mean() > 60000
)
print(result)

# Sort departments by average salary in descending order.
result = df.groupby('department')['salary'].mean().sort_values(ascending=False)
print(result)