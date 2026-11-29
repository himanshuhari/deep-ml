import numpy as np
def calculate_covariance_matrix(vectors: list[list[float]]) -> list[list[float]]:
    N=len(vectors[0]) #columns are enteries
    k=len(vectors)    #rows are feature

    vectors=np.array(vectors)
    #return np.cov(vectors) 

    demeaned_matrix=[] #is a k by N matrix

    for i in range(k):
        row=[]
        for j in range(N):
            row.append(vectors[i][j]-np.mean(vectors[i]))
        demeaned_matrix.append(row)
    
    return (((1/(N-1))*np.matmul(demeaned_matrix,np.transpose(demeaned_matrix)))).tolist()
