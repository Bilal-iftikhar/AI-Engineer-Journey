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
salary_array = df['salary'].to_numpy()
# Calculate the average salary using NumPy.
avg_salary = np.mean(salary_array)
print(avg_salary)

# Find employees earning above the average salary.
above_avg_salary_emp = df[df['salary'] > avg_salary]
print(above_avg_salary_emp)

# Calculate the average salary for each department using Pandas.
dept_avg_salary = df.groupby('department')['salary'].mean()
print(dept_avg_salary)

# Find the employee with the highest salary using NumPy and Pandas.
print(df[df['salary'] == np.max(salary_array)])


# Calculate the correlation between salary and experience using NumPy.
exp_array = df['experience'].to_numpy()
corr_rs = np.corrcoef(salary_array, exp_array)[0, 1]
print(corr_rs)