import math
h = input("Podaj swoja wysokosc w metrach: ")
h = float(h)
d = round(3.57 * math.sqrt(h) , 2)
print("odleglosc horyzontu od ciebie(kilometrch) wynosi: ", d)

