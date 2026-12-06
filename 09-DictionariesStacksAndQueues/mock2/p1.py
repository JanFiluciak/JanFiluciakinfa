def f(player1, player2):
    suma1 = 0
    for i in player1:
        if (i == "A" or i == "K" or i == "Q" or i == "J" or i == "T"):
            suma1 += 10
        else: 
            suma1 = suma1 + int(i)

    #suma2 = 0
    #for i in player2:
     #   if (i == "A" or i == "K" or i == "Q" or i == "J" or i == "T"):
      #      suma2 += 10
       # else: 
        #    suma2 = suma2 + int(i)
    karty = "AKQTJ"

    suma2 = 0
    for i in range(len(player2)):
        if (karty.__contains__(player2[i])):
            suma2 += 10
        else: 
            suma2 = suma2 + int(player2[i])
    return suma1>=suma2


if __name__ == "__main__": 
    print(f("AJ972", "AQT72")) 
    print(f("9532", "K8"))