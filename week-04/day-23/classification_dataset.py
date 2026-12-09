import pandas as pd

data = {
    'experience': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'projects_completed': [1, 2, 2, 3, 4, 5, 6, 7, 8, 9],
    'performance_score': [45, 50, 55, 60, 65, 70, 75, 80, 85, 95],
    'promoted': [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]
}

df = pd.DataFrame(data)

print(df)

# print("Features:")
# print(X)

# print("Target:")
# print(y)

# Exercise 1: Print the first five rows.
print(df.head())
# Exercise 2: Print the number of rows and columns.
print(df.shape)
# Exercise 3: Check whether the dataset contains missing values.
print(df.isnull().sum())
# Exercise 4: Separate features (X) and target (y).
X = df[['experience', 'projects_completed', 'performance_score']]
y = df['promoted']
print(X)
print(y)

# Exercise 5: Count how many employees were promoted and how many were not promoted.
not_promoted = y == 0
print("Not Promoted: ", not_promoted.sum())
promoted = y == 1
print("Promoted: ", promoted.sum())