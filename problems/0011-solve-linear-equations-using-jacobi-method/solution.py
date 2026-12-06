import numpy as np
def solve_jacobi(A: np.ndarray, b: np.ndarray, n: int) -> list:
    v=len(A) # no of rows of A
    u=len(A[0]) # no of columns of A

    x_old=[0 for i in range(len(A[0]))] #initialize x
    

    for k in range(n):
        x=[]
        for i in range(v):
            temp=0
            for j in range(u):
                if(j != i):
                    temp += A[i][j] * x_old[j]
                else:
                    temp=temp
            x.append((1/A[i][i])*((b[i])-(temp)))
        x_old=x.copy()

    x=[round(i,4) for i in x]

    return x