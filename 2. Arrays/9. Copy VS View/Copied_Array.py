import numpy as np

Array_1 = np.array([1,2,3])
Array_2 = Array_1.copy()
Array_2[0] = 4

print(Array_1)
print(Array_2)