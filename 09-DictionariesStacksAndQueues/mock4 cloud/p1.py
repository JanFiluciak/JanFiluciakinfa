def f(plates,codes):
    #print(plates,codes)
    count = 0
    for plate in plates:
        if plate[:2] in codes:
            count += 1
        





    return count










if __name__ == "__main__":
    
    plates = ['KR5233F', 'PO6987E', 'KR16179', 'BI7192L', 'KK12255', 'WA7930T', 'SK6922I', 'KK61108', 'KR90538', 'BI8052Q', 'KK54985', 'LU4864U']
    print(f(plates, ["KR", "LU"]))