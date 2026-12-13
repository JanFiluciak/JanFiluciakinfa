import os

def f(min_length):

    sciezka = os.path.join(os.path.dirname(__file__), "pets.txt")
    with open(sciezka, "r") as file:
        text = file.read()
        #print(text)
        count = 0
        splitted_text = text.split(" ")
        for word in splitted_text:
            letter = 0
            word_striped = word.strip()
            for znak in word_striped:
                if znak != ".":
                    letter += 1
                else:
                    print(znak)
            if letter>=min_length:
                count+=1
            





    return count



if __name__ == "__main__":
    print(f(5))