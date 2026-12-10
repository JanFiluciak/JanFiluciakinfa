sum = 0

for number in range(1,10):
    if not number % 2 != 0:
        continue
    sum += number

print('Sum of odd numbers is: ', sum)
