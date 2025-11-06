import numpy as np
'''# Example 1: Importing and Creating Arrays
#creating a 1D array
arr1 = np.array([1 , 2 , 3])
print("1d array is")
print(arr1)
# creating a empty array
arr2 =np.array([])
print(arr2)
print('2d array is')
# creatig a 2D array
arr3 = np.array([[1,2,3],[4,5,6]])
print(arr3)
# creating a 3D array
arr4 = np.array([[[1 ,2],[3,4],[4,5]]])
print('3d array is')
print(arr4) '''


#🧠 Example 2: Array Attributes
arr = np.array([[10, 20, 30], [40, 50, 60]])

print("Array:\n", arr)
print("Dimensions (ndim):", arr.ndim)
print("Shape (rows, columns):", arr.shape)
print("Size (total elements):", arr.size)
print("Data type (dtype):", arr.dtype)
print("Item size (bytes per element):", arr.itemsize) # itemsize shows the byte size of that dtype.

# changing datatypes

arr5 = np.array([1.1, 2.2, 3.4])
print("Original:", arr5, arr5.dtype)

# Convert to integer
arr_int = arr5.astype(int)
print("Converted to int:", arr_int, arr_int.dtype)