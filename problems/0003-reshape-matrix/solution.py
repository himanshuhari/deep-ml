import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    enteries=[]
    for i in range(len(a)):
        for j in range(len(a[0])):
            enteries.append(a[i][j])
    m=new_shape[0]
    n=new_shape[1]
    if (m*n != len(a[0])*len(a)):
        return []    
    reshaped_matrix=[]

    for i in range(m):
        row=[]
        for j in range(i*n,n+(i*n),1):
            row.append(enteries[j])
        reshaped_matrix.append(row)

    return reshaped_matrix
    if (m*n != len(a[0])*len(a)):
        return []