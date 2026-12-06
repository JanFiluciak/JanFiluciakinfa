first = input('Enter first letter: ')
last = input('Enter your last letter: ')
first_letter_code = ord(first)
last_letter_code = ord(last)
count  =  last_letter_code - first_letter_code
print(f'Netween {first} and {last} is {count} leters')