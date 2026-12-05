# argmin() in numpy

import numpy as np
a = np.array([11, -12, 45, 78, 96, -5])
print(np.argmin(a)) # 1

# 2D array
a1 = np.array([[2, 3, 0, 1], [56, 94, 100, -45], [-90, 0, 32, 23]])
print(np.argmin(a1)) # 8

# row wise argmin value
print(np.argmin(a1, axis=1)) # [2 3 0]

# column wise argmin value
print(np.argmin(a1, axis=0)) # [2 2 0 1]