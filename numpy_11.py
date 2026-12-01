# Arithemetic Operations with matrices

# add()

import numpy as np
a = np.array([[3, 2, 1], [3, 4, 5], [1, 3, 9]])
b = np.array([[5, 6, 1], [6, 2, 9], [4, 9, 2]])

print(a+b)
print('*'*25)
c = np.add(a, b)
print(c)

print(a+2) # broadcasting

d = np.subtract(a, b)
print(d)

e = np.multiply(a, b) # element by element multiplication
print(e)

f = np.divide(a, b) # division by zero not possible, otherwise element by element division
print(f)

# create a matrix of order (2, 2)

a1 = np.array([[1, 2], [3, 1]])
print(a1)

# create a square matrix of a1

b1 = np.square(a1)
print(b1)

c1 = np.sqrt(a1)
print(c1)

# dot product
# 1D
d1 = np.array([2, 3, 4, 6])
d2 = np.array([1, 0, 3, 2])

res = np.dot(d1, d2)   # 2*1 + 3*0 + 4*3 + 6*2 = 26
print(res) # 26

# dot product - 2D

d3 = np.array([[1, 2, 3], [5, 2, 7], [3, 4, 1]]) # 3*3 matrix
d4 = np.array([[1, 2, 0], [4, 0, 3], [0, 1, 0]])
res1 = np.dot(d3, d4)
print(res1)

# sum() function in numpy
d5 = np.array([2, 3, 4, 1, 1, 1, 9])
print(np.sum(d5))    # 21

d6 = np.array([[2, 2], [4, 7]])
print(np.sum(d6))   # 15

# We need to calculate row wise sum in numpy of 2D array
d7 = np.array([[3, 6, 8], [1, 9, 4]])
print(np.sum(d7, axis=1)) # for row sum axis = 1 in numpy
print(np.sum(d7, axis=0)) # for column sum axis = 0 in numpy