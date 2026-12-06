def f(array2D):
    x = len(array2D)
    
    for row_indeks in range(x): 
        row_sum = sum(array2D[row_indeks])
        column_sum = 0
        for column_indeks in range(x):
            column_sum += array2D[column_indeks][row_indeks]

        
        #print(array2D[row_indeks][column_indeks])
        if column_sum != row_sum:
            return False
    return True



if __name__ == "__main__":
    print(f([[3,7,2],[4,2,5],[5,2,1]]))
    print(f([[3,7,2],[4,2,5],[9,2,1]]))
