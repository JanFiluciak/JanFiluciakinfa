def f(array):
    min_value = array[0][0]
    min_row = 0
    min_column = 0
    for row_indeks in range(len(array)):
        #print(row_indeks)
        #print(array[row_indeks])
        for column_indeks in range(len(array[row_indeks])):
            print(array[row_indeks][column_indeks])
            if array[row_indeks][column_indeks] < min_value:
                min_value = array[row_indeks][column_indeks]
                min_row = row_indeks
                min_column = column_indeks
    #print(min_value)
    #print(min_row)
    #print(min_column)

      
    
    
    
    
    
    
    
    return min_row == min_column







if __name__ == "__main__":
    print(f([[7,2], [4,1], [5,6]]))