def f(x,y):
    count = 0
    for number in range(x,y):
        if number < 0 and number % 2 == 0:
            count += 1

    
    
    
    
    
    
    return count






if __name__ == "__main__":
    print(f(-7,8))