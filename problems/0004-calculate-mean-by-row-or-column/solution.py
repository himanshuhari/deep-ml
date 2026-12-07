import numpy as np
def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    m=len(matrix)
    n=len(matrix[0])
    if(mode=='row'):
        means=[]
        for i in range(m):
            total=0
            for j in range(n):
                total += matrix[i][j]
            means.append(float(total/n))
    else:
        means=[]
        for j in range(n):
        
            total=0

            for i in range(m):
                total += matrix[i][j]
            means.append(float(float(total/m)))

    return means