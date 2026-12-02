# Program to calculate square root using Math Library

import math

num = float(input("Enter a number: "))

if num >= 0:
    result = math.sqrt(num)
    print("Square root is:", result)
else:
    print("Square root of a negative number is not a real number.")
