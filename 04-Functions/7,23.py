def f(password):
    if len(password)>=6:
        for znak in password:
         if password.count(znak) != 1:
            result = False
            break
         else: 
            result = True

    else: 
       result = False

    return result
        
           

    

print(f("ax1523"))