number = input("Enter EAN-13 number: ")
if len(number) == 13:
    print("Good number")
    if number[0] == '5' and number[1] == '9' and number[2] == '0':
        print("Polish")
else:
    print("Wrong number")

