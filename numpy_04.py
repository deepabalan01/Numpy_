# ZERO MATRIX
# create a zero matrix with shape (2, 3)
# for this we use function zeros()
# create zero matrix in 2D
# so the order is (x, y)

import numpy as np
a = np.zeros([2, 3])  # dtype is float
print(a)
print(type(a))
print(a.dtype)

# Inorder to change the datatype
b = np.zeros([1, 3, 4], dtype=int)
print(b)
print(b.ndim)
print(type(b))
print(b.dtype)

print('*'*100)
# Create a zero matrix of order (4, 5)
c = np.zeros([4, 5], dtype=int)
print(c)
print(c.ndim)
print(type(c))
print(c.shape)
print(c.dtype)

print('*'*50)
# create 1D
d = np.zeros([5,], int)
print(d)
print('*'*50)
# create 3D
e = np.zeros([1, 2, 6], int)
print(e)

# repetition of 3D array, value of z indicates the number of times the array to be repeated
f = np.zeros([3, 1, 2], int)
print(f)
