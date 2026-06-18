import numpy as np

Array_1 = np.array([1,2,3,4,5])
Array_2 = Array_1.view()
Array_2[0] = 6

print(Array_1)
print(Array_2)