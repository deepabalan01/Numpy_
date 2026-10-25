# Identity Matrix
# We can use identity() or eye()

import numpy as np
a = np.identity(5, int)
print(a)

b = np.identity(3, float)
print(b)

c = np.identity(4, bool)
print(c)

print('*'*50)
d = np.eye(3, 2, dtype=np.bool_)
print(d)