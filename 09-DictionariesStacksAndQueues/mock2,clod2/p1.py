#p1.py) 
#Each letter of a word has a value: vowels (a, e, i, o, u) are worth 1 point, all other letters are worth 3 points. 
# Upper and lower case letters have the same value. 
# Define a function f(word1, word2) that returns True if word1 has a strictly higher value than word2, and False otherwise.
def f(word1,word2):
    #print(word1,word2)
    onepoint = ['a','o', 'i', 'u', 'e']
    count1 = 0
    count2 = 0
    result = False
    for letter1 in word1:
        if letter1 in onepoint:
            count1+=1
        elif letter1 not in onepoint:
            count1+=3
    for letter2 in word2:
        if letter2 in onepoint:
            count2+=1
        elif letter2 not in onepoint:
            count2+=3

    if count1 > count2:
        result = True






    return result
    










if __name__ == "__main__":
    print(f("apple", "kiwi"))
    print(f("sky", "banana"))