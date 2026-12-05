# sort() in numpy - sorts in ascending order

import numpy as np
a = np.array([45, 12, 10, 3, 49, 67, 2])
b = np.sort(a)
print(b)
print('*'*100)
#sorting in descending order
c = np.array([45, 12, 10, 3, 49, 67, 2])
d = np.sort(c)[::-1]
print(d)
print('*'*100)
# Sorting in 2D array
a1 = np.array([[4, 0, 2, 1], [8, 1, 5, 9], [7, 1, 5, 6]])
print(a1)
print('*'*100)
print(np.sort(a1)) # Row wise sorting in ascending order
print('*'*100)
print(np.sort(a1, axis=0)) # Column wise sorting in ascending order

# Question: sort a 2D array in descending order?
print('*'*100)
print(np.sort(a1)[:, ::-1]) # row wise sorting in descending order
print('*'*100)
print(np.sort(a1, axis=0)[::-1, :])

# Sort the entire array in descending order
print('*'*100)
print(np.sort(a1, axis=None)[::-1].reshape(a1.shape))
