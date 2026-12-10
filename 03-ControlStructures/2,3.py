print("Modes u can chose from: \n NORMAL \n SPORT \n EKO")
driving_mode = input("Enter driving mode: ")
distance = input("Enter distance in km: ")
if driving_mode == "SPORT":
    fuel_consumption = 10
    print("U entered sport mode your fuel consumption is: ", fuel_consumption)
elif driving_mode == "NORMAL":
    fuel_consumption = 8
    print("U entered normal mode your fuel consumption is: ", fuel_consumption)
elif driving_mode == "EKO":
    fuel_consumption = 5
    print("U entered eko mode your fuel consumption is: ", fuel_consumption)
    