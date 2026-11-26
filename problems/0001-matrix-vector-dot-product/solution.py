def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    
    n=len(a[0])
    m=len(a)
    p=len(b)

    result=[]
    if(n!=p):
        return -1;
    else:
        for i in range(0,m,1):
            total=0
            for j in range(0,n,1):
                total += a[i][j]*b[j]
            result.append(total)
        return result;

    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    pass