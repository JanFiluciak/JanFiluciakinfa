total_sum = 0

while True:
    number = int(input('Enter your number (0 to stop): '))

    if number == 0:
        break
    total_sum += number

print(f'The sum of your numbers os {total_sum}')