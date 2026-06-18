import numpy as np

Array_1 = np.array([[[1,2],[3,4]],[[5,6],[7,8]]])

for x in Array_1:
    for y in x:
        for z in y:
            print(z)
