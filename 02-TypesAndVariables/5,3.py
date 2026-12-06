a = float(input("Enter the lenght of the first cuboid side: "))
b = float(input("Enter the lenght of the second cuboid side: "))
c = float(input("Enter the lenght of the third cuboid side: "))

volume = a*b*c
surface_area = 2*a*b + 2*b*c + 2*a*c
print(f'The volume of cuboid is {volume}')
print(f'The surface area of the cuboid is {surface_area}')