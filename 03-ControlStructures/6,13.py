car_speed = int(input("Enter your speed: "))
max_speed = 140
min_speed = 40

if min_speed <= car_speed <= max_speed:
    print("The car speed is good")
else:
    print("Speed is bad")