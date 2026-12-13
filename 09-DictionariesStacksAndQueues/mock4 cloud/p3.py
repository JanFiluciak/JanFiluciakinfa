def f(board):
    for row_indeks in range(len(board)):
       row_arr = board[row_indeks]
       print(row_arr)
       #print(row_arr.count('X'))
       if row_arr.count('X')== 3:
            return 'X'
       if row_arr.count('O')== 3:
           return 'O'

       for col_indeks in range(len(row_arr)):
           #print(row_arr[col_indeks])
           col_arr = []
           for row_indeks2 in range(len(board)):
               col_arr.append(board[row_indeks2][col_indeks])
           if col_arr.count('X') == 3:
               return 'X'
           if col_arr.count('O') == 3:
               return 'O'

    diag1 = [board[0][0], board[1][1], board[2][2]]
    diag2 = [board[0][2], board[1][1], board[2][0]]
    if diag1.count('X')==3:
        return 'X'
    if diag1.count('O')==3:
            return 'O'
    if diag2.count('X')==3:
            return 'X'
    if diag2.count('O')==3:
            return 'O'
        
        
    




    return ''







if __name__ == "__main__":
    print(f([['X','O','X'],[' ','X','O'],['O',' ','O']]))