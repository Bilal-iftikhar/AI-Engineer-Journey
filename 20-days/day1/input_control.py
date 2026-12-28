# User input (always returns a string)
raw = input("Enter a number: ")
try:
    number = int(raw)
except ValueError:
    print("Not a valid number")
else:
    print(f"Double is {number * 2}")

# Imports
import math
from random import randint
print(math.sqrt(16), randint(1, 6))