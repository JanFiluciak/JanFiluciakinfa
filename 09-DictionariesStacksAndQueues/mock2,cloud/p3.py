def f(array2D):
    #print(array2D)
    diagonal_sum = 0
    reverse_diagonal_sum = 0
    for r_i in range(len(array2D)):
        for c_i in range(len(array2D[r_i])):
            #print(array2D[r_i][c_i])
            if r_i == c_i:
                diagonal_sum += array2D[r_i][c_i]
    #print(diagonal_sum)

            if c_i == len(array2D) -1 - r_i:
                print(c_i)
                reverse_diagonal_sum += array2D[r_i][c_i]
            

    print(reverse_diagonal_sum)    
    
    
    
    
    return True




if __name__ == "__main__":
    print(f([[1,2,3],[4,5,6],[7,8,9]]))