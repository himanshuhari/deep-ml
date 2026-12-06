import numpy as np
import math

def svd_2x2_singular_values(A: np.ndarray) -> tuple:
    B = np.matmul(np.transpose(A), A)
    B_eigenvalues, V = np.linalg.eigh(B)

    B_eigenvalues = B_eigenvalues[::-1]
    V = V[:, ::-1]

    B_eigenvalues = [math.sqrt(i) for i in B_eigenvalues]

    S = np.zeros((len(A), len(A[0])))

    for i in range(len(A)):
        for j in range(len(A[0])):
            if i == j:
                S[i][j] = B_eigenvalues[i]

    U = A @ V @ np.linalg.inv(S)

    return U, B_eigenvalues, np.transpose(V)