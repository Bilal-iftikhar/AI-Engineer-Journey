import pandas as pd

employees = {
    "id": [1, 2, 3, 4, 4, 5],
    "name": ["Ali", "Ahmed", "Sara", "Bilal", "Bilal", "Usman"],
    "department": ["IT", "HR", "IT", "Finance", "Finance", "HR"],
    "salary": [50000, 60000, 75000, 85000, 85000, 55000]
}

df = pd.DataFrame(employees)

# print(df)

# print(df.duplicated())

print(df[df.duplicated()])