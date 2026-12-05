# max() in numpy
# maximum of an array

import numpy as np
a = np.array([2, 8, 9, 34, 56, 7, 8, 1, 0])
b = np.max(a)
print(b)

# 2D array
a1 = np.array([[2, 7, 8], [3, 8, 10], [5, 6, 7]])
print(np.max(a1))

# maximum of row
print(np.max(a1, axis=1)) # [8 10 7]

# maximum of column
print(np.max(a1, axis=0)) # [5 8 10]