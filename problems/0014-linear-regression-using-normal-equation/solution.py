import numpy as np
def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:

    np.array(X)

    np.array(y)

    theta=np.linalg.inv((np.transpose(X) @ X )) @ (np.transpose(X)) @ (y)

    theta=[round(i,4) for i in theta]
    # Your code here, make sure to round
    return theta