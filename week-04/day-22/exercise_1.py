import numpy as np
import pandas as pd

data = {
    'employee_id': [1, 2, 3, 4, 5, 6, 7, 8],
    'name': ['Ali', 'Ahmed', 'Sara', 'Bilal',
             'Usman', 'Ayesha', 'Hamza', 'Zara'],
    'department': ['IT', 'HR', 'IT', 'Finance',
                   'HR', 'IT', 'Finance', 'HR'],
    'salary': [50000, 60000, 75000, 85000,
               55000, 90000, 70000, 65000],
    'experience': [1, 3, 5, 7, 2, 8, 4, 6]
}

df = pd.DataFrame(data)

print(df)
# Convert these three columns into NumPy arrays:
# - employee_id
# - salary
# - experience
salary_array        = df['salary'].to_numpy()
employee_id_array   = df['employee_id'].to_numpy()
experience_array    = df['experience'].to_numpy()

# Use NumPy to calculate:
# 1. Average salary
# 2. Maximum salary
# 3. Minimum salary
# 4. Total salary
# 5. Standard deviation of salaries
mean_rs = np.mean(salary_array)
max_rs = np.max(salary_array)
min_rs = np.min(salary_array)
total_rs = np.sum(salary_array)
sd_rs = np.std(salary_array)
# mean_rs = salary_array.mean()


# Find all salaries greater than 60,000 using NumPy:
high_salary = salary_array[salary_array > 60000]
print(high_salary)

# 80,000 or above	High
# 60,000–79,999	Medium
# Below 60,000	Low
df['salary_category'] = np.where(
    df['salary']  >= 80000, 'High', np.where(
        df['salary']  >= 60000, 'Medium', 'Low'
    )
)
print(df)