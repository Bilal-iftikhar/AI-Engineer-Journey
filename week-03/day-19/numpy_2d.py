import numpy as np

employees = np.array([
    [1, 50000],
    [2, 60000],
    [3, 75000],
    [4, 85000]
])


#Print the first employee's complete record.
print(employees[0])

#Print all employee IDs.
print(employees[:,0])

#Print all salaries.
print(employees[:,1])

#Print the salary of the third employee.
print("3rd salary",employees[2][1])

#Calculate the average salary.
print(employees[:, 1].mean())

#Find all employees with salaries greater than 60,000.
result = employees[:, 1] > 60000
filtered_employees = employees[result]
print(filtered_employees)


#Print the shape and dimensions.
print("Shape: ",employees.shape)
print("Dimensions: ",employees.ndim)