n = int(input('Enter number from your keyboard: '))
sum_even = 0

for number in range(1,n+1):
    if number % 2 == 0:
        sum_even += number

print(f'sum of even numbers is {sum_even}')