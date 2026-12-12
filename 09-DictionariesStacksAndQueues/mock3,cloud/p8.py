import os


def f(max_price, max_stock):
    products = []
    sciezka = os.path.join(os.path.dirname(__file__), "clothing.csv")
    with open(sciezka, "r") as file:
        next(file)
        for line in file:
            row = line.strip().split(",")
            name = row[1]
            size = row[3]
            price = float(row[5])
            stock = int(row[6])
            #print(row[5],row[6])
            if price < max_price and stock < max_stock:
                products.append(f"{name} {size}")
        #print(size,price,name)

            




    return products




if __name__ == "__main__":
    print(f(60, 40))