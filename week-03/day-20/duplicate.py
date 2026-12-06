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

# print(df[df.duplicated()])

# print(df[df.duplicated(subset=["id"])]) 
df = df.drop_duplicates() # remove duplicate
# print(df)

df = df.drop_duplicates(subset=["id"]) #remove with id
# print(df)

# print(df.dtypes)
df["salary"] = df["salary"].astype(float)
# print(df.dtypes)
print(df)

df["salary"] = pd.to_numeric(df["salary"], errors="coerce")
