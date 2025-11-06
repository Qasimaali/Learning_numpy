# 🧩 Topic 2 — Array Creation
import numpy as np

# From list
arr1 = np.array([1, 2, 3, 4])
print("Array from list:", arr1)

# From tuple
arr2 = np.array((10, 20, 30))
print("Array from tuple:", arr2)

# 2D array from nested lists
arr3 = np.array([[1, 2, 3], [4, 5, 6]])
print("\n2D Array:\n", arr3)

# 💡 2. Create Arrays Filled with Zeros, Ones, or Empty Values
zeros_arr = np.zeros((2, 3))   # 2 rows, 3 columns
ones_arr = np.ones((3, 2))     # 3 rows, 2 columns
empty_arr = np.empty((2, 2))   # random memory values

print("Zeros Array:\n", zeros_arr)
print("\nOnes Array:\n", ones_arr)
print("\nEmpty Array (uninitialized):\n", empty_arr)

#💡 3. Create Arrays with arange() and linspace()
arr1 = np.arange(0, 10, 2)      # start=0, stop=10, step=2
arr2 = np.linspace(0, 1, 4)     # 5 values between 0 and 1 give 5 value between 0 and one 

print("Using arange():", arr1)    
print("Using linspace():", arr2)


#💡 4. Create Identity Matrices eye or identity creates a square matrix on n size n is given parameter

I = np.eye(3)
print("Identity Matrix (3x3):\n", I)

J = np.identity(4)
print("\nIdentity Matrix (4x4):\n", J)
print(J.dtype)

# creating random arrays
#NumPy has a powerful random module (np.random) to create random numbers.
# Random floats between 0 and 1
arr1 = np.random.rand(2, 3)

# Random numbers from standard normal distribution
arr2 = np.random.randn(2, 3)

# Random integers between 10 and 50
arr3 = np.random.randint(10, 50, size=(3, 2))

print("Random Uniform (0-1):\n", arr1)
print("\nRandom Normal Distribution:\n", arr2)
print("\nRandom Integers (10–50):\n", arr3)

# 💡 6. Set a Random Seed
np.random.seed(42)
arr = np.random.randint(1, 100, size=(3, 3))
print("Same random numbers every run:\n", arr)

# 💡 7. Create Arrays from Existing Data
x = np.array([[1, 2, 3], [4, 5, 6]])

zeros_like_x = np.zeros_like(x)
ones_like_x = np.ones_like(x)
empty_like_x = np.empty_like(x)

print("Original Array:\n", x)
print("\nZeros like x:\n", zeros_like_x)
print("\nOnes like x:\n", ones_like_x)
print("\nEmpty like x:\n", empty_like_x)


