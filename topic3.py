import numpy as np

'''
# topic indexing in array
print("index in 1d array")
arr = np.array([1 , 2 ,3])
print(arr[2])
print("indexing in 2d array")
arr2 = np.array([ [ 3 ,1,2],[1,5,6]])
print(arr2[1 , 0])
print("indexing in 3d array")
arr3 = np.array([
    [
        [1 ,2],
        [3,4]
    ]
])
print(arr3[0 , 1 , 1])'''

#slicing in numpy arrays
# slicing in 1d array
x = np.array([4 ,3 ,2,1])
print(x[::])
print('1d array silicing ')
print(x[1:3])
#slicing with steps
print(x[::2])
print(x[1: : 2])

# slicing in 2d array
y = np.array([[1,2,3],[2 ,4,6]])
print("slicing in 2d array ")
print(y[0,: 3]) # syntax array_name[index_of_subarray , starting index , end_index]
# accesing element simultaneously
z = np.array([10, 20, 30, 40, 50])

# Select elements at positions 0, 2, and 4
print("Fancy indexed elements:", z[[0, 2, 4]])

# boolean indexing
arr4 = np.array([10, 25, 30, 45, 50])
mask = arr4 > 30
print("Mask:", mask)
print("Filtered elements:", arr4[mask])
# conditional filtering
arr = np.array([5, 10, 15, 20, 25, 30])

# Get elements greater than 15
print("Elements > 15:", arr[arr > 15])

# Get even numbers
print("Even numbers:", arr[arr % 2 == 0])

# Get elements less than or equal to 20
print("Elements <= 20:", arr[arr <= 20])


