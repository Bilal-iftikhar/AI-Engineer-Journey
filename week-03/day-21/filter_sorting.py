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


# Display employees whose salary is greater than 60,000 and experience is greater than 3 years.
result = (df['salary'] > 60000) & (df['experience'] > 3)
print(df[result])


# Display employees from the IT or Finance departments.
result = (df['department'] == 'IT') | (df['department']=='Finance')
#print(df[df.isin(['IT', 'Finance'])])
print(df[df['department'].isin(['IT', 'Finance'])])
print(df[result])
# Sort employees by salary in descending order.
df = df.sort_values('salary', ascending=False)
print(df)

# Display the top 3 highest-paid employees.
print(df.nlargest(3, 'salary'))

# Find the employee with the lowest salary.
print(df.loc[df['salary'].idxmin()])