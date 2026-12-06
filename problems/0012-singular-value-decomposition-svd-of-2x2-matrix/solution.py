import numpy as np
import math

def svd_2x2_singular_values(A: np.ndarray) -> tuple:
    B = np.matmul(np.transpose(A), A)

    if(B[0][0]==B[1][1]):
        theta=0.25 * np.pi
    else:
        theta=0.5 * np.arctan((2*B[0][1])/(B[0][0]-B[1][1]))
    
    R=np.array([[np.cos(theta),-np.sin(theta)],[np.sin(theta),np.cos(theta)]])

    D= np.transpose(R) @ B @ R
    
    B_eigenvalues=[]

    for i in range(len(D)):
        for j in range(len(D[1])):
            if(i==j):
                B_eigenvalues.append(D[i][j])

    V=R.copy()

    idx = np.argsort(B_eigenvalues)[::-1]

    B_eigenvalues = np.array(B_eigenvalues)[idx]
    V = V[:, idx]


    B_eigenvalues = [math.sqrt(i) for i in B_eigenvalues]

    S = np.zeros((len(A), len(A[0])))

    for i in range(len(A)):
        for j in range(len(A[0])):
            if i == j:
                S[i][j] = B_eigenvalues[i]

    U = A @ V @ np.linalg.inv(S)

    return U, B_eigenvalues, np.transpose(V)