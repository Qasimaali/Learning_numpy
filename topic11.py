import numpy as np
import numpy.ma as ma
'''
🧱 1. Structured Arrays
🧠 Concept:

A structured array lets you store heterogeneous data (like a database table) — where each column can have a different data type.

You can think of it like a NumPy version of a table
'''
data = np.array([
    (1, 'Alice', 85.5),
    (2, 'Bob', 92.0),
    (3, 'Charlie', 78.0)
], dtype=[('id', 'i4'), ('name', 'U10'), ('marks', 'f4')])

print(data['name'])   # Access by column name
# Output: ['Alice' 'Bob' 'Charlie']
# masked array

arr = ma.array([1, 2, 3, -99, 5], mask=[0, 0, 0, 1, 0])
print(arr.mean())
# Output: 2.75  (ignores -99)

# Memory layout (C(row major ) vs Fortran order(column major))
# 2x3 Array
arr = np.array([[1, 2, 3], 
                [4, 5, 6]])
print("Strides:", arr.strides)

# 'C' order (default) memory: [1, 2, 3, 4, 5, 6]
arr_c = np.array(arr, order='C')
print(arr_c)

# 'F' order memory: [1, 4, 2, 5, 3, 6]
arr_f = np.array(arr, order='F')
print(arr_f)

#print("C order flags:", arr_c.flags)
#print("F order flags:", arr_f.flags)

#Vectorization and performance optimization
size = 1000000
arr = np.arange(size)

# SLOW way (Python for loop)
def slow_add(arr):
    result = np.zeros(size)
    for i in range(size):
        result[i] = arr[i] + 5
    return result

# FAST way (Vectorized)
def fast_add(arr):
    return arr + 5

# The fast way is thousands of times faster!


# Working with NaN and Inf (np.isnan, np.isfinite)
'''
Concept:

np.nan (Not a Number): Represents an undefined mathematical result, like 0/0.

np.inf (Infinity): Represents a number too large to store, or a result like 1/0.

Problem: You can't use normal comparisons. np.nan == np.nan is always False!

Solution: Use special functions to find them.

'''
arr = np.array([1.0, 0.0, 5.0, -2.0])
results = arr / np.array([0.5, 0.0, 0.0, 0.0])

print("Results:", results)
# Output: [  2.  inf  inf -inf]

# Let's create a 'nan'
results[0] = np.nan # 0/0 would also create a nan

print("New results:", results)
# Output: [ nan  inf  inf -inf]

# How to find them:
print("Is it NaN?", np.isnan(results))
print("Is it infinite?", np.isinf(results))
print("Is it finite (not nan AND not inf)?", np.isfinite(results))

#Here's a breakdown of those advanced topics in a simple way.

'''11. Advanced Concepts
☐ Structured arrays

Concept: Think of a normal NumPy array like a list where every item is the same type (e.g., all numbers). A structured array is like a list where each item is a "row" containing different types of data, identified by "names" (like columns in a spreadsheet).

Example: You can store data for a person (name, age, and GPA) in a single array element.

Python
import numpy as np'''

# Define the 'columns': 'name' (string), 'age' (int), 'gpa' (float)
person_dtype = [('name', 'U10'), ('age', 'i4'), ('gpa', 'f8')]

# Create the array
students = np.array([('Alice', 20, 3.8), 
                   ('Bob', 22, 3.5)], dtype=person_dtype)

# Access all data for the first student
print("First student:", students[0])

# Access just the 'name' column for all students
print("All names:", students['name'])

# Access the 'gpa' of the second student
print("Bob's GPA:", students[1]['gpa'])
''''☐ Masked arrays

Concept: A masked array allows you to "hide" or "mask" certain elements, often to ignore missing or invalid data. Calculations (like finding the average) will automatically skip these masked values.

Example: You have temperature data, but one sensor failed (giving -99). You can mask it.

Python
import numpy.ma as ma'''

# Data with an invalid value (-99)
data = np.array([10, 20, -99, 30, 40])

# Create a masked array where -99 is hidden (masked)
masked_data = ma.masked_where(data == -99, data)

print("Masked data:", masked_data)
# Note: The -99 is now shown as '--'

# Calculating the mean ignores the masked value
print("Original mean (incorrect):", data.mean())
print("Masked mean (correct):", masked_data.mean())
'''☐ Memory layout (C vs Fortran order)

Concept: A 2D array is stored in your computer's 1D memory.

'C' order (Row-major): This is the default. It stores the array one full row at a time. (Like reading a book: left-to-right, then top-to-bottom).

'F' order (Column-major): It stores the array one full column at a time.

Why it matters: Accessing data in the same order it's stored is much faster. If your array is in 'C' order, looping over rows is fast. If it's in 'F' order, looping over columns is fast.

Python'''
# 2x3 Array
arr = np.array([[1, 2, 3], 
                [4, 5, 6]])

# 'C' order (default) memory: [1, 2, 3, 4, 5, 6]
arr_c = np.array(arr, order='C')

# 'F' order memory: [1, 4, 2, 5, 3, 6]
arr_f = np.array(arr, order='F')

print("C order flags:", arr_c.flags)
print("F order flags:", arr_f.flags)
'''☐ Strides and np.lib.stride_tricks

Concept: Strides tell NumPy how many bytes to jump in memory to get to the next element in a specific dimension.

Example: Imagine a 2x3 array of 64-bit integers (8 bytes each).

[[1, 2, 3],

[4, 5, 6]]

To go to the next column (e.g., from 1 to 2), you jump 8 bytes.

To go to the next row (e.g., from 1 to 4), you must jump over the whole first row, which is 3×8=24 bytes.

The strides would be (24, 8).

stride_tricks: This is a very advanced tool to create new views of an array (without copying data) by manually changing the strides. It's powerful but dangerous, as you can easily corrupt memory. It's often used to create "rolling windows" on data.

Python'''
arr = np.array([[1, 2, 3], [4, 5, 6]], dtype=np.int64)

# Strides are (bytes_to_next_row, bytes_to_next_column)
# 8 bytes per int64. 
# Next row = 3 * 8 = 24. Next col = 1 * 8 = 8.
print("Strides:", arr.strides) 
# Output: (24, 8)
'''☐ Vectorization and performance optimization

Concept: Vectorization is the practice of replacing slow Python for loops with fast NumPy operations that are applied to the entire array at once.

Why is it fast? NumPy operations are written in C (a fast language) and can often run in parallel on your CPU. A Python for loop is slow because it has to check types and handle overhead for every single element.

Python'''
size = 1000000
arr = np.arange(size)

# SLOW way (Python for loop)
def slow_add(arr):
    result = np.zeros(size)
    for i in range(size):
        result[i] = arr[i] + 5
    return result

# FAST way (Vectorized)
def fast_add(arr):
    return arr + 5

# The fast way is thousands of times faster!
# Working with NaN and Inf (np.isnan, np.isfinite)
'''
Concept:

np.nan (Not a Number): Represents an undefined mathematical result, like 0/0.

np.inf (Infinity): Represents a number too large to store, or a result like 1/0.

Problem: You can't use normal comparisons. np.nan == np.nan is always False!

Solution: Use special functions to find them.

Python'''
arr = np.array([1.0, 0.0, 5.0, -2.0])
results = arr / np.array([0.5, 0.0, 0.0, 0.0])

print("Results:", results)
# Output: [  2.  inf  inf -inf]

# Let's create a 'nan'
results[0] = np.nan # 0/0 would also create a nan

print("New results:", results)
# Output: [ nan  inf  inf -inf]

# How to find them:
print("Is it NaN?", np.isnan(results))
print("Is it infinite?", np.isinf(results))
print("Is it finite (not nan AND not inf)?", np.isfinite(results))

#☐ Using where() and select()
arr = np.array([-10, 5, 0, 22, -2])

# --- Using np.where ---
# If-else: If number is > 0, keep it, else set to 0
result_where = np.where(arr > 0, arr, 0)
print("where result (positive only):", result_where)


# --- Using np.select ---
# If-elif-else: 
conditions = [
    arr < 0,    # Condition 1 (if)
    arr == 0,   # Condition 2 (elif)
    arr > 0     # Condition 3 (elif)
]
choices = [
    'Negative', # Choice for Condition 1
    'Zero',     # Choice for Condition 2
    'Positive'  # Choice for Condition 3
]

# (No default needed here, but you could add default='Unknown')
result_select = np.select(conditions, choices)
print("select result (categories):", result_select)
