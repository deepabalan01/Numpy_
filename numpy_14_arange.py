# arange() function in numpy
# arange(start, stop, step)
# Always generates values in 1D.

import numpy as np
a = np.arange(1, 11)
print(a)
print(a.ndim)

# If we want to change the order we need to use reshape()

a1 = np.arange(2, 21, 2)
print(a1)

# create an array of order (5X5) in the range 1 to 25.

a2 = np.arange(1, 26).reshape([5, 5])
print(a2)
