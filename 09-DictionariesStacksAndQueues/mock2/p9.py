import os

def f(value):
    sciezka = os.path.join(os.path.dirname(__file__), 'data.csv')
    #with open("data.csv", "r") as file:
    #print(value)
    count = 0
    with open(sciezka, "r") as file:
        for line in file:
            line = line.strip()
            row = line.split(",")
            

            if row[0] == "id":
                continue
            if int(row[-1]) >= value:
                count += 1

            #print(row)
    
    
    return count










if __name__ == "__main__":
    print(f(9200))