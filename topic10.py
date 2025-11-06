import numpy as np
arr = np.array([1, 2, 3, 4, 5])
#Save an array
np.save('my_array.npy', arr)
# Load the array back
loaded = np.load('my_array.npy')
print(loaded)
# Output: [1 2 3 4 5]

#🗂️ 2. Saving and Loading Text Data
arr = np.array([[1, 2, 3],
                [4, 5, 6]])
np.savetxt('data.csv', arr, delimiter=',', fmt='%d')
#or
#np.savetxt('data.txt', arr)
data = np.loadtxt('data.csv', delimiter=',')
print(data)
# Output:
# [[1. 2. 3.]
#  [4. 5. 6.]]
#data = np.genfromtxt('data.csv', delimiter=',', skip_header=1, filling_values=0) we can also use to laod it will handle missing value



