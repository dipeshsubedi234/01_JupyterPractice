import numpy as np
arr = np.array([1, 6, 3, 8, 2, 9])
print(arr+10)

# loop
for i in arr:
    print(i+10)
""" 
NumPy performs operations on the whole array at once.
This is called vectorized computation and it is much faster than Python loops.
"""
# universal function
# a function that automatically works on every element of an array
arr=np.array([1,2,3,4,5])
print(np.sqrt(arr))

# example 2:Example 2: Absolute Value
numbers = np.array([-10,-20,-30])
print(np.abs(numbers))

# Example 3: Exponential
arr=np.array([1,2,3,4,5])
print(np.exp(arr))

# Example 5: Trigonometric Functions
angles = np.array([0,np.pi/2,np.pi])
print(np.sin(angles))

# advance multidimensional array
matrix = np.array([
    [10,20,30],
    [40,50,60]
])

print(matrix.sum())
print("column-wise sum:", matrix.sum(axis=0))
print("row-wise averages (axis):", matrix.mean(axis=1))

# Allocating a flat 1D sequence of 12 numbers
flat_array = np.arange(1, 13)
# Changing orientation structure to 3 rows and 4 columns
matrix_2d = flat_array.reshape(3, 4)
print(matrix_2d)
# Output:
# [[ 1 2 3 4]
# [ 5 6 7 8]
# [ 9 10 11 12]]
# Auto-calculate shape configuration structure
auto_matrix = flat_array.reshape(2, -1) # Results in 2 rows and 6 columns
print(auto_matrix)


# Student performance database: 3 distinct student tracks across 3 evaluation tests
raw_scores = np.array([
[85, 90, 78],
[60, 72, 65],
[92, 88, 95]
])
print("--- ADVANCED STUDENT GRADE DATA MANAGEMENT ---")
# Step 1: Extract test averages column-wise across the group
test_averages = raw_scores.mean(axis=0)
print("Calculated Mean Per Test:", test_averages)
# Step 2: Apply adjustment bonus vectors via Broadcasting
test_bonus_adjustments = np.array([2, 5, 3])
final_curved_scores = raw_scores + test_bonus_adjustments
print("\nCurved Balanced Matrices:\n", final_curved_scores)
# Step 3: Check global statistical boundaries using vector flattening
print("\nMinimum individual baseline point record:",
final_curved_scores.flatten().min())