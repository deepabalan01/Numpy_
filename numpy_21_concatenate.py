# concatenate two arrays

import numpy as np
a = np.array([3, 2, 0, 6, 4])
b = np.array([6, 8, 12, 90])
c = np.concatenate((a, b))
print(c)

a1 = np.array([[2, 0], [3, 4]])
b1 = np.array([[6, 9], [1, 5], [4, 3]])
c1 = np.concatenate((a1, b1))
print(c1)