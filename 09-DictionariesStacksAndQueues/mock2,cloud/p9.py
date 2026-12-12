import os

def f(department):
    total_sum = 0
    count = 0 
    #print(department)
    sciezka = os.path.join(os.path.dirname(__file__), "data.csv")
    with open(sciezka, "r") as file:
        #print(content)
        for row in file:
            row_row = row.strip().split(",")
            #print(row_row)
            if row_row[2] == department:
                total_sum += int(row_row[3])
                count += 1

            







    return round(total_sum / count, 2)








if __name__ == "__main__":
    print(f("Sales"))