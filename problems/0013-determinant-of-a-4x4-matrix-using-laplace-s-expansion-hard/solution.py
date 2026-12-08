def determinant_4x4(matrix: list[list[int|float]]) -> float:
    # Your recursive implementation here

    def determinant(mat: list[list[int|float]]) -> float:

        n=len(mat)

        if (n==1):
            return mat[0][0]

        if (n==2):
            return ((mat[0][0]*mat[1][1])-(mat[0][1]*mat[1][0]))

        def get_smaller_mat(a: list[list[int|float]],index) -> list[list[int|float]]:

            small_matrix=[[a[i][j] for j in range(n) if j != index] for i in range(1,n)]

            return small_matrix   

        total = 0 
        for i in range(n):
            total +=  ((-1)**(0+i)) * mat[0][i] * determinant(get_smaller_mat(mat,i))
        

        return total
    
    return determinant(matrix)

    pass