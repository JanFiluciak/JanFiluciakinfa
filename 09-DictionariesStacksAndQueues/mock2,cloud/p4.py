def f(sales):
    lowest_product = ""
    lowest_count = sum(next(iter(sales.values())))
    for product, quantity in sales.items():
        #print(product,quantity)
    #print(sales)
        count = sum(quantity)
        #print(count)
        if count < lowest_count:
            lowest_count = count 
            lowest_product = product

    
    
    
    
    return lowest_product, lowest_count









if __name__ == "__main__":
    print(f({"tea": [5,7,3], "coffee": [10,2,1], "juice": [10,4,4]}))