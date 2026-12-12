def f(seats,n):
    #print(seats,n)

    valid_row = 0
    for row in seats:
        streak = 0
        for seat in row:
            #print(seat_indeks)
            if seat == 'A':
                streak += 1            
                if streak >= n:
                    valid_row += 1
                    break
            else:
                streak = 0
          
                




    return valid_row




if __name__ == "__main__":
    seats = [
    ['A', 'A', 'B', 'A', 'A'],
    ['A', 'B', 'B', 'A', 'A'],
    ['A', 'A', 'A', 'A', 'B'],
    ['B', 'A', 'A', 'A', 'A'],
    ['A', 'B', 'A', 'A', 'A']]

    print(f(seats, 5))