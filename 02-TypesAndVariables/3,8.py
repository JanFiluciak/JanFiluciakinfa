
math = float(input("podaj swoja ocene z matemtyki: "))
art = float(input("podaj swoja ocene z plastyki: "))
music = float(input("podaj swoja ocene z music: "))
history = float(input("podaj swoja ocene z historii: "))
average = round((math + art + music + history)/4 , 2)
print("srednia twoich ocen wynosi: ", average)