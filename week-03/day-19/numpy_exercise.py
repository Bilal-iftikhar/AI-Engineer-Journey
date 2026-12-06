import numpy as np

salaries = np.array([45000, 55000, 65000, 75000, 85000])

#Print all salaries.
print(salaries)

#Calculate the average salary.
print("Average: ", salaries.mean())

#Find the highest salary.
print("Highest: " , salaries.max())

#Find the lowest salary.
print("Lowest: " , salaries.min())

#Increase every salary by 10%.
print("Increase: ", (salaries * 1.10))

#Calculate the total salary.
print("Total: ", salaries.sum())

#Find how many salaries are greater than 60000.
print("greater then 60000 :", np.sum(salaries > 60000))
result = salaries > 60000
print(result)
print(salaries[result])

#Print the array's shape, dimensions and data type.
print("Shape: ", salaries.shape)
print("Dimension: ", salaries.ndim)
print("dataTpe: ", salaries.dtype)



#Print the first salary.
print("First salary: ", salaries[0])


#Print the last salary.
print("Last salary: ", salaries[-1])


#Print the first three salaries.
print("First 3 salary: ", salaries[:3])


#Print salaries between 55,000 and 75,000 inclusive.
result = (salaries >= 55000) & (salaries <= 75000)
print(salaries[result])

result = np.logical_and(
    salaries >= 55000,
    salaries <= 75000
)
print(salaries[result])


#Replace every salary below 60,000 with 60,000.
salaries[salaries < 60000] = 60000
print(salaries)