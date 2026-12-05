import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

employees = {
    "id": range(1, 11),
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

print(df)

# Display the number of rows and columns.
print(df.shape)
# [ ] 3. Display the data types and dataset information.
print(df.info())

# [ ] 4. Calculate the mean salary.
print(df['salary'].mean())
# [ ] 5. Calculate the median salary.
print(df['salary'].median())
# [ ] 6. Calculate the standard deviation of salaries.
print(df['salary'].std())
# [ ] 7. Find the minimum and maximum salary.
print(df['salary'].min())
print(df['salary'].max())
# [ ] 8. Calculate the average salary by department.
print(df.groupby('department')['salary'].mean())
# [ ] 9. Generate the statistical summary using describe().
print(df.describe())


