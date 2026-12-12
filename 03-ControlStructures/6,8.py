person_name1 = input("1. Enter your name: ")
person_age1 = int(input("1. Enter your age: "))
person_name2 = input("2. Enter your name: ")
person_age2 = int(input("2. Enter your age: "))


if person_age1 > 18 and person_age2 > 18:
    print("u r both adults")
elif person_age1 < 18 and person_age2 < 18:
    print("u r both children ")
elif person_age2 < 18 and person_age1 > 18:
    print(f"{person_name2} u r underaged, and {person_name1} u r adult")
else:
    print(F"{person_name1} u r underaged and {person_name2} u r adult")