import os



def f(extention):
    count_dict = {}
    sciezka = os.path.join(os.path.dirname(__file__), "files.txt")
    with open(sciezka, "r") as file:
        for line in file:
            #print(line)
            name = line.strip()
            #print(name)
            ext = name.split(".")
            #print(ext)
            if ext in count_dict




    return {}



if __name__ == "__main__":
    print(f("docx"))