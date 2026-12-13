def f(arr):
    even = []
    odd = []

    for number in arr:
        if number % 2 == 0:
            even.append(number)
        else:
            odd.append(number)


    return even + odd








if __name__ == "__main__":
    print(f([3, 8, 5, 2, 7, 4]))