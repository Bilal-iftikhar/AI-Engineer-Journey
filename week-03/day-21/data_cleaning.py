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

# 1   Find missing values in each column	isnull().sum()
print(df_clean.isnull().sum())
# 2	Remove duplicate rows	drop_duplicates()
df_clean = df_clean.drop_duplicates()

# 3	Fill missing salary with average salary	fillna()
avg_salary = df_clean['salary'].mean()
df_clean['salary'] = df_clean['salary'].fillna(avg_salary).to_numpy(int)

# 4	Fill missing department with Unknown	fillna()
df_clean['department'] = df_clean['department'].fillna('Unknown')

# 5	Fill missing experience with median experience	fillna()
med_exp = df_clean['experience'].median()
df_clean['experience'] = df_clean['experience'].fillna(med_exp).to_numpy(int)

# 6	Remove rows where employee ID is duplicated, keeping the first	drop_duplicates()
df_clean = df_clean.drop_duplicates(
    subset=['employee_id'],
    keep='first'
)
# 7	Verify that no missing values remain	isnull().sum()
print(df_clean.isnull().sum())
