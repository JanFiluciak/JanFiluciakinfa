def f(n):
    number = 1
    count = 0
    while count < n:
        number += 1
        is_prime = True

        for i in range(2,number):
            if number % i == 0:
                is_prime =  False
                break

        if is_prime:
            count += 1
   

    return number

print(f(3))