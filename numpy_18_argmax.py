# argmax() in numpy

import numpy as np
a = np.array([2, 8, 9, 34, 56, 7, 8, 1, 0])
print(np.argmax(a))  # gives the index of highest element i.e, index 4 of element 56.

# argmax() in 2D array
a1 = np.array([[2, 7, 8], [3, 8, 10], [5, 6, 7]])
print(np.argmax(a1)) # 5

# row wise maximum index
print(np.argmax(a1, axis=1)) # [2 2 2]

# column wise maximum index
print(np.argmax(a1, axis=0)) # [2 1 1]