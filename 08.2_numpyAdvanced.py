"""
Element-wise matrix execution, universal functions
(ufuncs), algebraic models, exponential powers
"""
import numpy as np
arr=np.array([1,2,3,4,5])
print(arr+10) #vectorized computation

# loop
for i in arr:
    print(i+10)

# mathematical computations
#universal function(ufuncs):
"""
A function that automatically works on every element of an array.
"""
arr=np.array([1,2,3,4])
print(np.sqrt(arr))

arr=np.array([4,9,16,25])
print(np.sqrt(arr))

# Absolute value of numbers
arr=np.array([-1,-2,-3,-4])
print(np.abs(arr))

# exponential numbers
arr=np.array([1,2,3,4])
print(np.exp(arr))

# logarithm values
arr = np.array([1,2,4,8])
print(np.log(arr))

# trigonometric function also
angles = np.array([0,np.pi/2,np.pi])
print(np.sin(angles))

# Advanced Multi-Dimensional Aggregations
matrix = np.array([
    [10,20,30],
    [40,50,60]
])
#sum of entire matrix
print(matrix.sum())

# Column-wise Sums
print("column wise sums:", matrix.sum(axis=0))
print(matrix.mean(axis=0))

# row wise sum
print("row wise sums:", matrix.sum(axis=1))
print(matrix.mean(axis=1))

# maximum of axis o
print(matrix.max(axis=0))

# maximum of axis 1
print(matrix.max(axis=1))

"""
scores = np.array([
 [70,80,90],
 [60,75,85],
 [95,88,92]
])

# Find:
# 1. Total score of each student
# 2. Average of each test
"""

# Reshaping and Orientation
# Reshape changes the structure but not the data.
# create 1D array
arr = np.arange(1,13)
print(arr)

#3*s4 matrix
print(arr.reshape(3,4))

# not the same numbers of data in each row
print(arr.reshape(2,-1))


# transpose of the matrix
# converting rows into column and column into rows is called transpose of the matrix
arr = np.array([
 [1,2,3],
 [4,5,6]
])

print(arr.T)

# flatten: everything to be written in a single line that is called the flaten
print(arr.flatten())

#assignment 2:
"""
arr = np.arange(1,17)
 Convert to 4x4
 Print transpose
 Print flatten
"""

# Broadcasting
arr = np.array([1,2,3])
print(arr + 10)

matrix = np.array([
 [1,2,3],
 [4,5,6]
])

vector= np.array([10,20,30])
print(matrix+vector)
# numpy repeats vector not the matrix that is called basic rule of the broadcasting: