import numpy as np
def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    if(len(a[0]) != len(b)):
        return -1
    c=np.matmul(np.array(a),np.array(b))
    return c.tolist()
    #other way ofcourse is just a loop with dot product and appending a list with rows