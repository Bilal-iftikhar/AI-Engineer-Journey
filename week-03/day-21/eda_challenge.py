import pandas as pd
import numpy as np

data = {
    'employee_id': [1, 2, 3, 4, 5, 5, 7, 8],
    'name': ['Ali', 'Ahmed', 'Sara', 'Bilal', 'Usman', 'Usman', 'Hamza', 'Zara'],
    'department': ['IT', 'HR', 'IT', 'Finance', 'HR', 'HR', 'Finance', None],
    'salary': [50000, 60000, np.nan, 85000, 55000, 55000, np.nan, 65000],
    'experience': [1, 3, 5, np.nan, 2, 2, 4, 6]
}

df = pd.DataFrame(data)
df_clean = df.copy()

# Display the cleaned dataset's shape.
print(df_clean.shape())

# Calculate average salary by department.
result = df_clean.groupby('department')['salary'].mean()

# Find the department with the highest average salary.
result = df_clean.groupby('department')['salary'].mean()
print(result.idxmax())

# Find the employee with the highest salary.
result = df_clean.loc[df_clean['salary'].idxmax()]
print(result)

# Calculate the correlation between salary and experience.
result = df_clean['salary'].corr(df_clean['experience'])
print(result)
# Generate a statistical summary using describe().
result = df_clean.describe()
print(result)

# Check whether any duplicate employee IDs remain.
result = df_clean.duplicated().sum()
print(result == 0)