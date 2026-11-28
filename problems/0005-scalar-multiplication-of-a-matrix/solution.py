def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    m=len(matrix)
    matrix2=[]
    for i in range(m):
        matrix2.append([nums * scalar for nums in matrix[i]])
    return matrix2

    pass