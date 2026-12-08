def determinant_4x4(matrix: list[list[int|float]]) -> float:
    # Your recursive implementation here

    def get_smaller_mat(a: list[list[int|float]],index) -> list[list[int|float]]:

        small_matrix=[]

        for i in range(1,len(a),1):
            enteries=[]                  #we only care with the determinant along any row which i am 
            for j in range(len(a[0])):   #keeping as along row 0
                if(j != index):
                    enteries.append(a[i][j])
            small_matrix.append(enteries)

        return small_matrix


    def determinant_2by2(mat2: list[list[int|float]]) -> float:
        return ((mat2[0][0]*mat2[1][1])-(mat2[0][1]*mat2[1][0]))

    def determinant_3by3(mat3: list[list[int|float]]) -> float:
        total=0
        for i in range(len(mat3[0])):
            total += ((-1)**(0+i)) * mat3[0][i] * determinant_2by2(get_smaller_mat(mat3,i))
        return total
    
    total = 0
    for i in range(len(matrix[0])):
        total += ((-1)**(0+i)) * matrix[0][i]*determinant_3by3(get_smaller_mat(matrix,i))
    
    return total

    pass