light_switch1 = bool(input(' Enter True/False for swirch one: '))
light_switch2 = bool(input(' Enter True/False for swirch two: '))
bulbs_on = 0
if light_switch1:
    bulbs_on +=1

if light_switch2:
    bulbs_on += 2

print(bulbs_on)