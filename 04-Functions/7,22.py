def f(name):
    result = "" 
    
    for znak in name.split(" "):
        result += znak[0]
            

    return result

print(f("Internet of Things"))