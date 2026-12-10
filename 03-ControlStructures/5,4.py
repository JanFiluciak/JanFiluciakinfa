import random

number_to_guess = random.randint(1,100)
user = 0

while user != number_to_guess:
    user = int(input('Enter your guess: '))

    if user < number_to_guess:
        print('Too low, Try again')
    elif user > number_to_guess:
        print('Too high, Try again')
    else: 
        print('Good job u guessed')