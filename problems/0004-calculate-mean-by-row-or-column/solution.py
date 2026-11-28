import numpy as np
def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    m=len(matrix)
    n=len(matrix[0])
    if(mode=='row'):
        means=[]
        for i in range(m):
            means.append(np.mean(matrix[i]))
    else:
        means=[]
        for j in range(n):
            column=[]
            for i in range(m):
                column.append(matrix[i][j])
            means.append(np.mean(column))

    return means