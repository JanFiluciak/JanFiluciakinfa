def f(text):
    words = text.lower().split(" ")
    dictionary = {}

    for word in words:
        if word not in dictionary:
            dictionary[word] = 1
        else:
            dictionary[word] += 1

    wordword = ""
    max_count = 0

    for key,value in sorted(dictionary.items()):
        if value > max_count:
            max_count = value
            wordword = key

    return wordword


            
    
    
    
    
    
    





if __name__ == "__main__":
    print(f("cat the and dog and the bird"))