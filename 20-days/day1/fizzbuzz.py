# Exercise 
# print 1 to 30, but "Fizz" for multiples of 3, "Buzz" for multiples of 5, "FizzBuzz" for both.
start =1
while (start <= 30):
    if(start % 3):
        print("Fizz")
    elif (start % 5):
       print("Buzz")
    else:
     print("FizzBuzz")
    start = start + 1
