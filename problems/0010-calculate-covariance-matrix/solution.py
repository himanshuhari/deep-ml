import numpy as np
def calculate_covariance_matrix(vectors: list[list[float]]) -> list[list[float]]:
    N=len(vectors[0]) #columns are enteries
    k=len(vectors)    #rows are feature
    vectors=np.array(vectors)
    return np.cov(vectors)
