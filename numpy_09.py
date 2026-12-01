# How to change order of 2D array of order (4, 3).

import numpy as np
a = np.array([[1, 2, 1], [5, 3, 1], [6, 4, 8], [9, 4, 3]])
print(a)
print('*'*50)

# To change order of matrix we use reshape()
b = a.reshape([3, 4])
print(b)

c = a.reshape([12])       # 1D
print(c)

d = a.reshape([1, 1, 12]) # 3D
print(d)

# create a (4, 4) matrix
# convert to (2, 8) matrix
# convert it into 3D matrix

mat1 = np.array([[2, 0, 3, 1], [1, 9, 5, 3], [7, 4, 3, 0], [2, 8, 7, 1]])
convt_mat = mat1.reshape([1, 2, 8])
print(convt_mat)

# create a (4, 5) matrix
# convert it into (5, 4) matrix
# convert it into 3D, (2, 10) matrix
# convert it into 1D

mat2 = np.array([[2, 3, 1, 6, 3], [4, 8, 9, 2, 0], [3, 0, 7, 5, 1], [6, 9, 1, 7, 4]])
con_mat = mat2.reshape([5, 4])
con_mat1 = mat2.reshape([1, 2, 10])
con_mat2 = mat2.reshape([20])
print(con_mat)
print(con_mat1)
print(con_mat2)
