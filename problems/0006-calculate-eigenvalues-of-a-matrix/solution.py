import numpy as np
def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    A=np.array(matrix)
    eigenvalues=list(np.linalg.eigvals(A))
    eigenvalues.sort(reverse=True)
    return eigenvalues