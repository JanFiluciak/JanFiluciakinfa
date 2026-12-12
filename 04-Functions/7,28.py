def f(dice):
    current_count = 1
    max_count = 1
    best_digit = dice[0]


    for i in range(1,len(dice)):
        if dice[i] == dice[i-1]:
            current_count += 1
        else:
            current_count = 1   
        if current_count > max_count:
            current_count = max_count
            best_digit = dice[i]

    return best_digit










    

print(f("2133555"))