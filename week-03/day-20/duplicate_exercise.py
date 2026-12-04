import pandas as pd
employees = {
    "id": [1, 2, 3, 4, 4, 5, 6],
    "name": ["Ali", "Ahmed", "Sara", "Bilal", "Bilal", "Usman", "Ayesha"],
    "department": ["IT", "HR", "IT", "Finance", "Finance", "HR", "IT"],
    "salary": ["50000", "60000", "75000", "85000", "85000", "55000", "90000"]
}

df = pd.DataFrame(employees)
# display employee dataset
print(df)

# Check the data types of all columns.
print(df.dtypes)

#Find all duplicate records.
print(df[df.duplicated()])

# Display duplicate records based on employee ID.
print(df[df.duplicated(subset=['id'])])

#Remove duplicate records based on employee ID.
df = df.drop_duplicates(subset=['id'])
print(df)

# Convert salary from object/string to numeric.
df['salary'] = df['salary'].astype(int)
# Calculate the average salary after conversion.
avg = df['salary'].mean()
print(avg)

print(df)
print(df.dtypes)