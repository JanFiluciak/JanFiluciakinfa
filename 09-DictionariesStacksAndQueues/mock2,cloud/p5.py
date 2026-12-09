import os



def f(min_length,letter):
    #print(min_length, letter)
    path = os.path.join(os.path.dirname(__file__), "data.txt")
    count = 0
    letter = letter.lower()

    with open(path,"r") as file:
        text = file.read().split()
    clean_text = ""
    #print(text)
    for final_word in text:
        if final_word.isalpha():
            clean_text += final_word
        else: 
            clean_text 
        #googlowalem nazwe funkcji ktora pozwala aby byly tylko litery
    words = clean_text.split()
    for word in words:
        if len(words) >= min_length and len(words) >= letter in word:
            count += 1
    

    
    
    
    return count











if __name__ == "__main__":
    print(f(5, "e"))