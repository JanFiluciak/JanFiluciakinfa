how_much = float(input("How many hours did u spend on the parking: "))

if 0 < how_much < 1 :
    print("u r free to go")
elif 1 <= how_much < 3 :
    print("u must pay 5pln")
elif 3 <= how_much < 6 :
    print("u must pay 15pln")
elif 6 <= how_much:
    print("u must pay 20pln")
