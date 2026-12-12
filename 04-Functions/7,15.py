def f(detector):
    sum = 0
    for znak in detector:
        if znak == "+":
            sum += 1
            #print(sum)
        elif znak == "-":
            sum -= 1

        if sum >= 3:
            return True
        
        

    return False



if __name__ == "__main__":
    print(f("+-+++-+---"))