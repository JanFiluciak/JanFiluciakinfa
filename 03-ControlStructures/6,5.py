temp = int(input("Enter your temperature: "))

if temp >= 35:
    print("Too fucking hot its dangerous!!")
elif temp > 30 and temp < 35:
    print("its really hot")
elif temp > 15 and temp < 30:
    print("nice temp")
elif temp > 0 and temp < 15:
    print("its cold")
else:
    print("carefull its freezenig outside")