tic_tac_toe_board = [
   ['X', 'O', 'X'],
   [' ', 'X', 'O'],
   ['O', ' ', 'X']]

for row in tic_tac_toe_board:
    for col in tic_tac_toe_board:
        print(col,end = '')

    print(row,end = '')