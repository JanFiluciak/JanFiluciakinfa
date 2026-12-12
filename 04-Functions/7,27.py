def f(product_code):
    result = False
    sum = 0
    if len(product_code) == 4:
        for znak in product_code[:3]:
            sum += int(znak)
            if sum % 7 == int(product_code[3]):
                result =  True
            else:
                result = False

    return result
            
               
        

    

print(f("1114"))