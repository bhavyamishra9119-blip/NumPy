import numpy as np

Array_1 = np.array([[1,2],[3,4]])
Array_2 = Array_1.reshape(-1)

print(Array_2.shape)

Array_3 = np.array([[[1,2],[3,4]],[[5,6],[7,8]]])
Array_4 = Array_3.reshape(-1)

print(Array_4.shape)