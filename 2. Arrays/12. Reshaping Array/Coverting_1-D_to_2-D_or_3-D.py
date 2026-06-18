import numpy as np

Array_1 = np.array([1,2,3,4,5,6,7,8,9,10,11,12])

Array_2 = Array_1.reshape(4,3)
Array_3 = Array_1.reshape(4,3,1)

print(Array_1.shape)
print(Array_2.shape)
print(Array_3.shape)