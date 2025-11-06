import numpy as np
arr = np.array([1,2,3])
arr1 = np.array([
    [1],
    [2],
    [3]
])
print(arr + arr1)
# broadcasting rule 
# Match shapes from right to left — dimensions must be equal or one of them must be 1.”
#The result shape takes the maximum size in each dimension.”

''' copy vs view in numpy, both creates copy but view is just like refrence pointer i.e changes reflect in main array'''
x = np.array([1,23,21])
y = x.copy()
z=x.view()
print("copying x to y and creating z as view of x")
print(x , " " , y," " ,z)
print("changes made to original array x that is changing x[1] = 45")
x[1]=45
print(x , " " , y," " ,z)
