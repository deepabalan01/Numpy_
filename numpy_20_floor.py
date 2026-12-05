# floor() in numpy

# create a 4 by 4 matrix with decimal values

import numpy as np
a = np.array([[2.5, 6.1, 4.5, 8.5], [4.7, 9.5, 3.6, 2.2], [5.8, 9.3, 5.6, 1.1], [3.2, 5.7, 3.4, 2.2]])
print(a)
print(a.ndim)

# floor()
print(np.floor(a))  # new array is returned with the decimal part being removed.
print(np.ceil(a))   # new array is returned with nearest higher integer.
print(np.round(a))

