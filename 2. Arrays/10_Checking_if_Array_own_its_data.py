import numpy as np

Array_1 = np.array([1,2,3,4])
Array_2 = Array_1.copy()
Array_3 = Array_1.view()

print(Array_2.base)
print(Array_3.base)