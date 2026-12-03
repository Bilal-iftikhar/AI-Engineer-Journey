import numpy as np

numbers = np.array([10, 20, 30, 40, 50])

#print(numbers)
#print(type(numbers))
#print(numbers.shape)
#print(numbers.ndim)
#print(numbers.dtype)

numbers = [10, 20, 30, 40]
result = numbers * 2
#print(result)

numbers = np.array([10, 20, 30, 40])
result = numbers * 2
#print(result)


numbers = np.array([10, 20, 30, 40])
#print(numbers + 5)
#print(numbers - 5)
#print(numbers * 2)
#print(numbers / 2)
#print(numbers ** 2) #what is this?


salary = np.array([50000, 60000, 75000, 85000, 65000])


#print("Sum:", np.sum(salary))
#print("Mean:", np.mean(salary)) # average value
#print("Maximum:", np.max(salary))
#print("Minimum:", np.min(salary))
#print("Standard Deviation:", np.std(salary))

employees = np.array([[
    [1, 50000, '123'],
    [2, 60000, '123'],
    [3, 75000, '123'],
    [4, 85000, '123123']
],[
    [1, 50000, '123'],
    [2, 60000, '123'],
    [3, 75000, '123'],
    [4, 85000, '123123']
]])

print(employees)
print("Shape:", employees.shape) #(number_of_rows, number_of_columns)
print("Dimensions:", employees.ndim)
print("Size:", employees.size)