name = input('Emter your name: ')
surname = input('Enter your surname: ')
full_name = name + surname
characters_in_name = len(name)
characters_in_surname = len(surname)
characters_in_fullname = characters_in_surname + characters_in_name
print(f' Your name has {characters_in_name} charaxters \n Your surname has {characters_in_surname} characters \n Your full name has {characters_in_fullname} characters')