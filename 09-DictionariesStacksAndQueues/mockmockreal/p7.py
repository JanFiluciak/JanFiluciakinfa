#Define a function f(filename) that returns the total amount of money spent that is written in the given text file. 
#Each amount is written as the € sign followed by a whole number, e.g. €102. Use regular expressions.
import os
def f(filename):
    total = 0
    sciezka = os.path.join(os.path.dirname(__file__), "report.txt")
    with open(sciezka, "r") as file:
        next(file)
        text = file.read()
        text_done = text.split(" ")
        for word in text_done:
            word_striped = word.strip()
            #if len(word_striped)>0:
            if word_striped[:1] == "€":
                number = ''
                for znak in word_striped:
                    if znak.isdigit():
                        number += znak
                total+=int(number)


                
                

                    
                
                


    return total














if __name__ == "__main__":
    print(f("report.txt"))