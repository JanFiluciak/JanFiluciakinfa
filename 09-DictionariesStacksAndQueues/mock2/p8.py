def f(expression):
    #print(expression)
    items = expression.split(' ')
    #print(items)
    #print(items.pop())
    items.reverse()
    x = -1
    y = -1
    result = 0
    stack = []
    while items:
        item = items.pop()
        #print(item)
        if item == "+" :
            items.append(x + y)
            x=-1
            y=-1
        elif item == "-":
            items.append(x - y)
            x=-1
            y=-1
        else: 
            if (len(items) == 0):
                return int(item)
            if x == -1:
               x = int(item)
            elif y == -1:
               y = int(item)
        print(items)

        


            

   
    
    
    




    return 666666666







if __name__ == "__main__":
    print(f("2 7 + 4 3 + +"))