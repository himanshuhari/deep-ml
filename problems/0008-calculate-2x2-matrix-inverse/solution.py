def inverse_2x2(matrix: list[list[float]]) -> list[list[float]] | None:

    import numpy as np

    adj_matrix=[[matrix[1][1],-matrix[0][1]],[-matrix[1][0],matrix[0][0]]]

    matrix=np.array(matrix)


    if(np.linalg.det(matrix)==0):
        return None

    detA=np.linalg.det(matrix)

    result=(np.array(adj_matrix)*(1/detA)).tolist()
    return result

    pass