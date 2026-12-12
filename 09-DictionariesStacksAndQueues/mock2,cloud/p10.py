def f(array):
    #print(array)
    max_value = array[0][0]
    max_row = 0
    max_col = 0
    
    for row_indeks in range(len(array)):
        row_array = array[row_indeks]
        for col_indeks in range(len(row_array)):
            value = row_array[col_indeks]
            #print(value)
            if value > max_value:
                max_value = value
                max_row = row_indeks
                max_col = col_indeks
    #print(max_col, max_row, max_value)
    last_row = len(array)-1
    last_col = len(array[max_row]) - 1
    print(last_row,last_col)

    if max_row == 0 or max_row == last_col or max_col == 0 or max_col == last_col:
        return True

    
    






    return False







if __name__ == "__main__":
    print(f([[5,1],[2,8],[3,4]]))