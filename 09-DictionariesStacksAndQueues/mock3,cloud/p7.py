import os


def f(genre):
    books = []
    sciezka = os.path.join(os.path.dirname(__file__), "books.csv")
    with open(sciezka, "r") as file:
        for line in file:
            row = line.strip().split(",")
            #print(row)
            if row[2] == genre:
                books.append(row)
        #print(books)
        books.sort(key=year)
    return books

def year(row):
    return int(row[3])

def subject(row):
    return row[0]




    


if __name__ == "__main__":
    print(f("Dystopian"))