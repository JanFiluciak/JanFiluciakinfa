def bmi_category(weight, height_cm):
    height_m = height_cm/100
    bmi = weight/(height_m ** 2)
    rounded_bmi = round(bmi,2)
    print("twoje bmi to: ", rounded_bmi)
    if rounded_bmi < 18.5:
        return "niedowaga"
    elif rounded_bmi < 25:
        return "norma"
    elif rounded_bmi < 30:
        return "nadwaga"
    else:
        return "otylosc"
    

    

print(bmi_category(50,180))
print(bmi_category(127,186))
print(bmi_category(87,181))