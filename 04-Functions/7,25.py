def f(x,y):
    result = 0
    count = 0
    for i in range(x,y):
        if i % 3 == 0 and i % 2 == 0 and i % 4 != 0:
            result += i
            count += 1



    return result, count

print(f(1,20))