age = int(input("enter your age: "))


if age <= 13:
    print("child")
elif 13 < age <= 19:
    print("teen")
elif 19 < age <= 64:
    print("adult")
elif 65 < age <= 1500:
    print("older")
elif 1500 < age:
    print("dead")