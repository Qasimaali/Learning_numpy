import numpy as np
# 5. Reshaping & Manipulating Arrays
print("topic is reshape")
#1 reshape() changes the shape of numpy array , without changing data , note total element must remain same
#It returns a view (not a copy) → changes reflect in both arrays this point is very importatant, 
a =np.array([1,2,3,4])
print(a)
b = a.reshape(2,2)
print(b)
c = b.reshape(4,1)
c[0][0]=10
print(c)
print(a) # changes also refelect in a see in output
print('\n')

print("topic is ravel vs flatten")
#2. 🔁 2️⃣ ravel() vs flatten() both convert multidimesioanl to 1d array flatten makes copy not reflect in original array
arr = np.array([[1, 2, 3],[4, 5, 6]])
print(arr.ravel())   # [1 2 3 4 5 6]
#print(arr.flatten()) # [1 2 3 4 5 6]
print(arr) 
print('\n')


print("topic is 🔃 3️⃣ transpose() and swapaxes()")
# transpose
arr = np.array([[1, 2, 3],[4, 5, 6]])
print(arr.T)
# or print(np.transpose(arr))
#swapaxes Swaps any two axes in an n-dimensional array
arr2 = np.array([
    [
        [1,2,3],
        [4,5,6]
    ],
    [
        [7,8,9],
        [10,11,12]
    ]
])
print(arr2.shape)
print('\n')
arr3= np.swapaxes(arr2,1,2)
print(arr3," ",arr3.shape)



