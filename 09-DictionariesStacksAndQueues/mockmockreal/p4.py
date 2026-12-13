#A dictionary contains the names of products in a computer store and the number of pieces in stock. 
# Define a function f(stock, min_quantity) that returns an alphabetically sorted array of the products whose number of pieces is less than min_quantity (they must be ordered again). 
def f(stock, min_quantity):
    result = []
    for product in stock:
        #print(product)
        if stock[product]< min_quantity:
            result.append(product)
            result.sort()



    

    return result




if __name__ == "__main__":
    stock = {'Laptop': 15, 'Desktop PC': 10, 'Monitor': 25, 'Keyboard': 50, 'Mouse': 60, 'External Hard Drive': 30, 'Printer': 12, 'Router': 20, 'USB Flash Drive': 100, 'Graphics Card': 8}
    print(f(stock, 15))
    print(f(stock, 25))