def f(amount_to_pay):

    coins_5 = amount_to_pay // 5
    rest = amount_to_pay % 5
    coins_2 = rest // 2
    rest1 = rest % 2
    coins_1 = rest1

    return coins_2 + coins_5 + coins_1



if __name__ == "__main__":
    print(f(23))