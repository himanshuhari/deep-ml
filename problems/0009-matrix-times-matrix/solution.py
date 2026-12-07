import numpy as np
def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    if(len(a[0]) != len(b)):
        return -1
    def multiply(X, Y):
        result = [[0 for i in range(len(b[0]))] for j in range(len(a))]

        for i in range(len(a)):
            for j in range(len(b[0])):
                for k in range(len(a[0])):
                    result[i][j] += X[i][k] * Y[k][j]

        return result    
    c=multiply(a,b)
    return c
    