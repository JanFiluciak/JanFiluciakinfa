name = input('Enter your name: ')
surname = input('Enter your surname: ')
full_name = name + ' ' +  surname
initials  = full_name[0] + full_name[len(name) + 1]
print(initials.upper())
