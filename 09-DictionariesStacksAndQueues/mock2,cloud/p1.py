def f(word1,word2):
    #print(word1,word2)
    point1 = 0
    point2 = 0

    for letter in word1:
        if letter == "a" or letter == "o" or letter == "u" or letter == "i" or letter == "e" :
            point1 += 1
        else: 
            point1 += 3
    #print(point1)
    for letter in word2:
        if letter == "a" or letter == "o" or letter == "u" or letter == "i" or letter == "e" :
            point2 += 1
        else: 
            point2 += 3

    if point1 > point2:
        return True
    else: 
        return False

    







if __name__ == "__main__":
    print(f("konstantynopolitanczykowianeczka", "banana"))