import numpy as np
print("dot product in numpy must include key word' linalg'")
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print()
print("dot product of vector 'a' and 'b' is ")
print(np.dot(a , b))
# matrix multiplication
print()
print("topic is matrix multiplication")
A = np.array([[1, 2],
              [3, 4]])
B = np.array([[2, 0],
              [1, 3]])

print(np.matmul(A, B)) # or print(A @ B) @ is also used
print(A@B)
# determinant of matrix
print("topic is determinant")
print()
print("determenant of a matrix is")
print(np.linalg.det(A))
print()
print("topic in inverse of  a matrix B is ")
print(np.linalg.inv(B))

#5. Eigenvalues & Eigenvectors — np.linalg.eig()
print("topic is eigen value and eigen vector")
Z = np.array([[4, -2],
              [1,  1]])

values, vectors = np.linalg.eig(Z)

print("Eigenvalues:", values)
print("Eigenvectors:\n", vectors)

# system of linea equation
'''
3x + 1y = 9
1x + 2y = 8
→ x = 2, y = 3
'''
A = np.array([[3, 1],
              [1, 2]])
b = np.array([9, 8])

x = np.linalg.solve(A, b)
print(x)
# Output: [2. 3.]









