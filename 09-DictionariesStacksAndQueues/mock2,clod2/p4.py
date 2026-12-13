#A dictionary contains product names and a list of the numbers of items sold in subsequent months.
#Define a function f(sales) that returns the name of the product with the lowest total number of items sold.
def f(sales):
    lowest_product = None
    lowest_total = None
    for product, quantity in sales.items():
        count = sum(quantity)
        if lowest_total is None or count < lowest_total:
            lowest_total = count
            lowest_product = product

    return lowest_product

def g(sales):
    return min(sales, key=lambda product: sum(sales[product]))










if __name__ == "__main__":
    print(f({"tea": [5,7,3], "coffee": [10,2,1], "juice": [4,4,4]}))