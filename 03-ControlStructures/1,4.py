balance = 600
total_payment = int(input("Enter payment u have to make: "))

if total_payment > balance:
    print("BRAK WYSTARCZAJACEJ SUMY SRODKOW")
else: 
    print("PLATNOSC UISZCZONA")