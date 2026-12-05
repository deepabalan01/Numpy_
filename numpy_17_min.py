# min() in numpy

import numpy as np
a = np.array([2, 8, 9, 34, 56, 78, 1, 0, -29])
print(np.min(a))

# create a 2D array and find min
a1 = np.array([[2, 7, 8], [3, 8, 10], [5, 6, 7]])
print(np.min(a1))  # 2

# find min of row
print(np.min(a1, axis=1)) # [2 3 5]

# find min of column
print(np.min(a1, axis=0)) # [2 6 7]