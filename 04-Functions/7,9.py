def f(number,even):
    sum = 0
    for znak in str(number):
        cyfra = int(znak)
    
    
        if even:
            if cyfra % 2 == 0:
                sum += cyfra

        else:
            if cyfra % 2 != 0:
                sum += cyfra

    
        
                


    return sum

    
              




    

if __name__ == '__main__':
    print(f(3124,True))