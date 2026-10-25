# shape and size of 2D arrays using numpy

import numpy as np
a = np.array([[1, 2, 3], [4, 5, 6]])
print(a)
print(a.ndim)
print(a.shape)
print(a.size)
print('*'*100)

# shape and size of 3D arrays using numpy

b = np.array([[[2, 3, 1], [4, 3, 1]]])
print(b.ndim)
print(b.shape)
print(b.size)
print('*'*100)
# shape and size of 1D array

c = np.array([1, 2, 3, 4, 5, 6, 7])
print(c.ndim)
print(c.shape)
print(c.size)
print(c.dtype)