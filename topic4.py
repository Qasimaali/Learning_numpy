# 🧩 1️⃣ Elementwise Operations in numpy arrays
import numpy as np
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
'''✅ Concept:
NumPy broadcasts arrays (matches shapes) and performs operations element by element.
It’s vectorized, so it’s much faster than loops.'''
print(a + b)   # [5 7 9]
print(a - b)   # [-3 -3 -3]
print(a * b)   # [ 4 10 18]
print(a / b)   # [0.25 0.4  0.5 ]
print(a ** 2)  # [1 4 9]

# ⚙️ 2️⃣ Universal Functions (UFuncs)
'''✅ Concept:

“UFunc” = Universal Function → operates elementwise on arrays.'''

a = np.array([1, 4, 9, 16])
print(np.sqrt(a))   # Square root → [1. 2. 3. 4.]
print(np.exp(a))    # e^x → [2.718, 54.598, 8103.083, 8886110.52]
print(np.log(a))    # Natural log → [0. 1.386 2.197 2.773]
print(np.add(a, 10))# Adds 10 to each element → [11 14 19 26]
print(np.multiply(a,3))


#🧮 3️⃣ Aggregations (Summaries over axes)
'''✅ Concept:
axis=0 → column-wise
axis=1 → row-wise
No axis → whole array'''
arr = np.array([[1, 2, 3],[4, 5, 6]])
print(np.sum(arr))        # 21 (all elements)
print(np.min(arr))        # 1
print(np.max(arr))        # 6
print(np.mean(arr))       # 3.5
print(np.std(arr))        # 1.7078
print(np.var(arr))        # 2.9167
#🔸 Axis-wise Aggregation
print(np.sum(arr, axis=0))   # Sum of each column → [5 7 9]
print(np.sum(arr, axis=1))   # Sum of each row → [6 15]

'''4️⃣ Comparison Operators

Used to compare elements in arrays — result is a Boolean array.'''
a = np.array([1, 2, 3, 4])
b = np.array([2, 2, 2, 2])
print(a == b)   # [False  True False False]
print(a > b)    # [False False  True  True]
print(a < b)    # [ True False False False]

# logical operation
a = np.array([1, 2, 3, 4])
# elementwise logical conditions
print(np.logical_and(a > 1, a < 4))  # [False  True  True False]
print(np.logical_or(a < 2, a > 3))   # [ True False False  True]
print(np.logical_not(a > 2))         # [ True  True False False]
cond = a > 3
print(np.any(cond))  # True if any element True → True
print(np.all(cond))  # True if all elements True → False
'''✅ Concept:

np.any() → checks if at least one condition is True

np.all() → checks if all conditions are True'''

# some concepts
''' 
👇

🧮 1️⃣ Variance — np.var()

Variance measures how far the numbers in a dataset are spread out from the mean (average).

If all values are close to the mean → variance is small.
If they are far apart → variance is large.
'''





