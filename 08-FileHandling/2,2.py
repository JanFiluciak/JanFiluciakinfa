seven_wonders = [
"Great Wall of China",
"Petra",
"Christ the Redeemer",
"Machu Picchu",
"Chichen Itza",
"Roman Colosseum",
"Taj Mahal"
]


file_name = 'seven_wonders.txt'
seven_wonders1 = sorted(seven_wonders)



with open(file_name, 'w') as file:
    for item in seven_wonders1:
        file.write(item + '\n' )