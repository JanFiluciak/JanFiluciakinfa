#Each line of the file countries.txt contains a country, its capital and its population, separated by a comma and a space. 
# Define a function f(min_population) that returns an array of the capitals of countries whose population is at least min_population, 
# in the order from the file.
import os
def f(min_population):
    result = []
    sciezka = os.path.join(os.path.dirname(__file__), "countries.txt")
    with open(sciezka, "r") as file:
        for line in file:
            line_cleared = line.strip().split(', ')
            #print(line)
            stolica = line_cleared[1]
            if int(line_cleared[2]) >= min_population:
                result.append(stolica)
            

    return result





if __name__ == "__main__":
    print(f(50000000))
    print(f(38260000))