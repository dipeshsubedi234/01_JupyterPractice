#python list
numbers={1,2,3,4,5,6,7,8,9}
print(numbers)
# using numpy
import numpy as np
numbers=np.array([1,2,3,4,5,6,7,8,9])
print(numbers)

#The Operator Behavioral Divergence Case
# The addition operator + behaves fundamentally differently depending on your sequence type:

#python list concatenation
a=[1,2,3]
b=[5,6,7]
print(a+b)

# numpy vectorize addition
a=np.array([1,2,3])
b=np.array([5,6,7])
print(a+b)

#Creating NumPy Arrays
'''NumPy includes various optimization routines to quickly allocate arrays without defining individual list
components manually. Guide the class through these 5 primary construction methods:

'''
#method 1: np.array
arr=np.array([1,2,3,4,5,6,7,8,9])
print(arr)
#default zero
arr=np.zeros(5)
print(arr)

# np.ones()
arr=np.ones(5)
print(arr)

# np.arrange
arr=np.arange(5,50)
print(arr)

#lp.linespace()
arr=np.linspace(1,10,5)
print(arr)

#Array indexing and slicing
# Accessing, cutting, and grabbing blocks from structural elements follows Python sequence expectations but
# features substantial efficiency upgrades. Have students initialize this base demonstration array:
arr = np.array([10, 20, 30, 40, 50])
print(arr[-1])

# slicing
print(arr[2:4])

# 2D array
# 2️⃣ Two-Dimensional Arrays (Rows and Columns)
matrix = np.array([
    [5, 10, 15],
    [20, 25, 30],
    [35, 40, 45]
])

print(matrix[0, 1])  # Output: 10  (Row 0, Column 1)
print(matrix[2, 0])  # Output: 35  (Row 2, Column 0)

# slicing
# Slicing 2D (Extracting entire rows or columns)
# matrix[:, 1] means "all rows, but only column 1"
print(matrix[:, 1])  # Output: [10, 25, 40]

# matrix[1, :] means "row 1, and all columns"
print(matrix[1, :])  # Output: [20, 25, 30]

# 4️⃣ Boolean Indexing (Filtering by Condition)
arr = np.array([1, 6, 3, 8, 2, 9])

# Get all elements greater than 5
print(arr[arr > 5])  # Output: [6, 8, 9]

