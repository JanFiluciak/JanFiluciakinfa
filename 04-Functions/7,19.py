def f(number):
    sum = 0
    digits = str(number)
    for znak in digits:
        if digits.count(znak)>1:
            sum += int(znak)


    return sum

print(f(10271))