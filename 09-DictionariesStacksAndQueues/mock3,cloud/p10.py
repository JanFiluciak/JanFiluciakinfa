import os


def f(genre,filename):
    sciezka_in = os.path.join(os.path.dirname(__file__), "books.csv")
    sciezka_out = os.path.join(os.path.dirname(__file__), filename)
    count = 0
    with open(sciezka_in, "r") as infile:
        next(infile)
        with open(sciezka_out, "w") as outfile:
            for line in infile:
                row_arr = line.strip().split(",")
                title = row_arr[0]
                author = row_arr[1]
                if row_arr[2] == genre:
                    outfile.write(f'{title} - {author}\n')
                    count += 1
                




    return count










if __name__ == "__main__":
    print(f("Fiction", "fiction.txt"))