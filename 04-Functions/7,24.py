def f(expression):
    result = 0
    znak_matem = 1

    for znak in expression:
        if znak == "+":
            znak_matem = 1
        elif znak == "-":
            znak_matem = -1
        else:
            result += znak_matem * int(znak)


    return result

print(f("2+3"))