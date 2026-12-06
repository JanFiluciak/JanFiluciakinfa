import os 


def f(first_letter, last_letter):
    sciezka = os.path.join(os.path.dirname(__file__), 'data.txt') 
    with open(sciezka, 'r', encoding='utf-8') as file:
        text = file.read()
        words = text.split(' ')
        count_first = 0 
        count_last = 0
        for word in words:
            if word[0] == first_letter:
                count_first += 1
            if word[len(word) - 1] == last_letter:
                count_last += 1
        return count_first, count_last
       
        
        
    
 

    







if __name__ == "__main__":
    print(f('a','b'))