# 1
# import statistics

# marks = [70, 80, 90, 100]

# print(statistics.mean(marks))
# print(statistics.median(marks))


# import module2

# print("Module name ", __name__)

# def greet():
#     print("hello from module")




# 1. What is a Python module?
# A Python module is a file containing Python code such as functions, variables and classes that can be reused in another program.


# 2. Why do we use modules in Python?
# 1. Code Reusability
# 2. Code Organization
# 3. Easy Maintenance
# 4. Avoid rewriting code


# 3. Difference between import math and from math import sqrt

import math

print(math.sqrt(25))

from math import sqrt

print(sqrt(25))


# 4. Purpose of as keyword

import math as m

print(m.sqrt(25))


# 5. Five standard library modules

# 1. math - Mathematical operations
# 2. random - Generates random numbers
# 3. os - Interacts with the operating system
# 4. datetime - Works with dates and times
# 5. sys - Provides system-specific functions


# 6. Program to calculate the square root using math module

import math

num = int(input("Enter a number: "))

result = math.sqrt(num)

print("Square root is:", result)


# 7. Program to generate a random number between 1 and 100

import random

num = random.randint(1, 100)

print("Random number is:", num)
