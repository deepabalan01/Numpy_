# Slicing in numpy

import numpy as np
a = np.array([3, 8, 9, 1, 2, 4, 5, 89, 23, 4, 5, 12, 56, 12])

# Through indexing we can collect values from array a.

print(a[2])  # prints 9

# Indexing works start:stop:step

print(a[2:6]) # prints [9 1 2 4]

# Slicing in different combinations

print(a[::-1]) # reverses the array

print(a[2::2]) # [9 2 5 23 5 56 ]

print(a[:3]) # [3 8 9]

print(a[:2:-3]) # [12 5 89 2]

print(a[5:-1]) #4 to 56 (-1 is not included)

print(a[5:-3]) # values 4 to 5

print(a[:-3]) # values 3 to 5

print(a[:-2]) # values 3 to 12

print(a[-1:]) # [12]

print(a[:]) # array a itself

print(a[:9]) # values 3 to 23

print(a[:2]) # [3 8]

print(a[::-1]) # reverses the array a

print(a[-2:]) # [56 12]

print(a[2:10:2]) # [9 2 5 23]