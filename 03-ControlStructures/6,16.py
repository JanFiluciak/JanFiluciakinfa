product = input("What u wanna wash(jacket/underwear/shoes): ")
washing_time = 0
rinse = input("U wnt extra rinse?(y/n)")
spin = input("U wnt extra spin?(y/n)")

if product == 'jacket':
    washing_time = 40
    if rinse == 'y':
        washing_time  = washing_time + 9
        if spin == 'y':
            washing_time = washing_time + 15
        else:
            washing_time = washing_time
            
    else: 
        if spin == 'y':
            washing_time = washing_time + 15
        else:
            washing_time = washing_time
    print(washing_time)
if product == 'underwear':
    washing_time = 70
    if rinse == 'y':
        washing_time  = washing_time + 9
        if spin == 'y':
            washing_time = washing_time + 15
        else:
            washing_time = washing_time
    else: 
        if spin == 'y':
            washing_time = washing_time + 15
        else:
            washing_time = washing_time
    print(washing_time)
if product == 'shoes':
    washing_time = 20
    if rinse == 'y':
        washing_time  = washing_time + 9
        if spin == 'y':
            washing_time = washing_time + 15
        else:
            washing_time = washing_time
    else: 
        if spin == 'y':
            washing_time = washing_time + 15
        else:
            washing_time = washing_time
    print(washing_time)
