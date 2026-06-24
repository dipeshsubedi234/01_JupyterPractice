"""
#Numpy Basics => Numerical python
# backbone for nearly the entire data science, engineering,
 machine learning, and artificial intelligence ecosystem in Python

# Mathematical Calculations
# Scientific Computing
# Data Analysis & ML/AI

# Why NumPy Over Standard Python?
1. Blazing Fast Speed:
2. Minimal Memory Footprint
3. Vectorized Operations

# Installation and Environment Setup
pip install numpy
"""

# import numpy as np # numpy is the explicit library name
                   # np is the universally accepted industry-standard alias
                   # used to  minimize typing clutter during heavy data pipelines.

# 2. Arrays vs Python Lists
"""
Understanding exactly how arrays diverge from native Python structures
is critical before handling raw machine-learning data pipelines.
"""
# standard python list syntax
numbers=[10,20,30,40]
print(numbers)
# output format: [10, 20, 30, 40]

# numpy array syntax:
import numpy as np
numbers=np.array([10,20,30,40])
print(numbers) # in output format no commas

# Divergence Case
# using same operator
# The addition operator + behaves fundamentally differently depending on your sequence type:

# 1. python list concatenation
a=[1,2,3,4]
b=[5,6,7,8]
print(a+b)

#2. NumPy Array: Vectorized Addition
a=np.array([1,2,3,4])
b=np.array([5,6,7,8])
print(a+b)

# differnt numpy arrays
# method 1: np.array()
arr=np.array([1,2,3,4])
print(arr)

# method 2: np.zeroes
arr=np.zeros(5)
print(arr)

# method 3:
arr=np.ones(5)
print(arr)

# method 4:
arr=np.arange(1,11)
print(arr)

# method 5:
arr=np.linspace(1,10,5)
print(arr)

# Array Indexing, Slicing & Filtering
#  One-Dimensional Arrays
arr=np.array([10,20,30,40])
#1. indexing
print(arr[0])
print(arr[3])
print(arr[-1])
print(arr[-4])

#2. slicing
print(arr[0:2]) # print first two elements
print(arr[1:3]) #print 2nd and 3r item

# two dimensional array work on rows and column
matrix=np.array([[1,2,3],
                 [4,5,6],
                 [7,8,9]])
print(matrix[0,1]) #row o and column 1
print(matrix[1,2])  # row 1 and col  2
# slicing we use ;
print(matrix[:, 1])
print(matrix[1, :])

#  Boolean Indexing
arr = np.array([1, 6, 3, 8, 2, 9])
# Get all elements greater than 5
print(arr[arr > 5]) #




