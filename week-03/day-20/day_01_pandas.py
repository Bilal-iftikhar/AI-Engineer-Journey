import pandas as pd

# employees = {
#     "id": [1, 2, 3, 4, 5, 6],
#     "name": ["Ali", "Ahmed", "Sara", "Bilal", "Usman","Mubeen"],
#     "department": ["IT", "HR", "IT", "Finance", "HR", "IT"],
#     "salary": [50000, 60000, 75000, 85000, 55000, 67000],
#     "nominal_interest": [50, 65, 75, 75, 44, 67],

# }

# df = pd.DataFrame(employees)

# #print(df)

# # print(df.head())       # First 5 rows
# # print(df.tail(2))      # Last 2 rows
# # print(df.shape)        # Rows and columns
# # print(df.columns)      # Column names
# # print(df.index)        # Index information
# # print(df.dtypes)       # Data types
# # print(df.info())       # DataFrame structure
# # print(df.describe())   # Statistical summary

# # print(df["salary"])
# # print(df[["nominal_interest", "salary"]])

# # print(df)    # select a row by position
# # print(df.iloc[3, 3]) # Select a particular value

# high_salary = df[df["salary"] > 60000]

# print(high_salary)

# it_employees = df[df["department"] == "IT"]

# print(it_employees)


employees = {
    "id": [1, 2, 3, 4, 5, 6],
    "name": ["Ali", "Ahmed", "Sara", "Bilal", "Usman", "Ayesha"],
    "department": ["IT", "HR", "IT", "Finance", "HR", "Finance"],
    "salary": [50000, 60000, 75000, 90000, 55000, 85000],
    "experience": [2, 4, 5, 7, 3, 8]
}

df = pd.DataFrame(employees)

# print complete dataset frame
print(df)

#print first 3 emplyees
print(df.head(3))

#print only name and salary column
print(df[['name','salary']])

#Average salary
print(df['salary'].mean())

#employee highest salary
print(df.loc[df['salary'].idxmax()])

#employees whose salary is greater than 60,000.
high_salary = df[df["salary"] > 60000]
print(high_salary)

#all employees working in the IT department.
id_dept = df[df["department"] == 'IT']
print(id_dept)

#employees with more than 4 years of experience.
four_year_exp = df[df['experience'] > 4]
print(four_year_exp)

#Print the number of rows and columns.
print(df.shape)

#Display the statistical summary using describe().
print(df.describe())