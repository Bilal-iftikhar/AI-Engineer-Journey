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

# Display the first 5 rows	head()
print(df.head(5))
# 2	Display the last 3 rows	tail()
print(df.tail(3))
# 3	Display dataset dimensions	shape
print(df.shape)
# 4	Display column names	columns
print(df.columns)
# 5	Display dataset information	info()
print(df.info())
# 6	Display data types	dtypes
print(df.dtypes)
# 7	Count missing values in each column	isnull().sum()
print(df.isnull().sum())
# 8	Count duplicate rows	duplicated().sum()
print(df.duplicated().sum())