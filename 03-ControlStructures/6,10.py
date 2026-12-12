dog_age = int(input("Enter your dogs age: "))
dog_years = 0
final = 0
if dog_age == 1:
    print("Your dog is 10,5 human years")
elif dog_age == 2:
    print("Your dogs age is 21 human years")
elif dog_age > 2:
    final = 17 + dog_age*4 - 8
print(f"Your dogs age in dog years if: {final}")
