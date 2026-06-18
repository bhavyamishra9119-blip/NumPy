import numpy as np

Array_1 = np.array([[[1,2],[3,4]],[[5,6],[7,8]]])

for x in np.nditer(Array_1):
    print(x)