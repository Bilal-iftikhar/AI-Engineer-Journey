import pandas as pd
import numpy as np

employees = {
    "id": [1, 2, 3, 4, 5, 6, 7],
    "name": ["Ali", "Ahmed", "Sara", "Bilal", "Usman", "Ayesha", "Hamza"],
    "department": ["IT", "HR", "IT", "Finance", "HR", "IT", "Finance"],
    "salary": [50000, 60000, 75000, 85000, 55000, 90000, 70000],
    "experience": [2, 4, 5, 7, 3, 8, 6]
}

df = pd.DataFrame(employees)

# Avg Salary
print(df['salary'].mean())

# highest salary
print(df.loc[df['salary'].idxmax()])

# lowest salary
print(df.loc[df['salary'].idxmin()])

# Calculate average salary by department using groupby().
result = df.groupby("department")["salary"].mean()
print(result)

# Find employees earning above the overall average salary.
above_average = df[df['salary'] > df['salary'].mean()]
print(above_average)

# Sort employees by salary from highest to lowest.
sorted_employees = df.sort_values(
    by='salary',
    ascending=False
)
print(sorted_employees)

# Create a new column named bonus equal to 10% of salary.
df['bonus'] = df['salary'] * 0.10

# Create a new column named annual_salary equal to salary multiplied by 12.
df['annual_salary'] = df['salary'] * 12