
import pandas as pd
import numpy as np

employees = {
    "id": [1, 2, 3, 4, 5, 6],
    "name": ["Ali", "Ahmed", "Sara", "Bilal", "Usman", "Ayesha"],
    "department": ["IT", "HR", None, "Finance", "HR", "IT"],
    "salary": [50000, 60000, np.nan, 85000, 55000, 90000],
    "experience": [2, 4, 5, np.nan, 3, 8]
}

df = pd.DataFrame(employees)

# # print all
# print(df)

# # print is_null
# print(df.isnull())

# #Count missing values in each column.
# print(df.isnull().sum())

# #Display only rows containing missing values.
# print(df[df.isnull().any(axis=1)])

# # Calculate the total number of missing values in the DataFrame.
# print(df.isnull().sum().sum())

#Fill missing department
# print(df['department'].fillna('UNKNOWN'))

#Fill missing salary with mean
# print(df['salary'].fillna(df['salary'].mean()))

#Fill missing salary with median 
# print(df['salary'].fillna(df['salary'].median()))

print(df.isnull().sum())
