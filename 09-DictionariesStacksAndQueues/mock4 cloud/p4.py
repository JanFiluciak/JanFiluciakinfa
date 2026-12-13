def f(price_list,percent):
    #print(price_list,percent)
    prices_reduced = {}
    for product, price in  price_list.items():
        discounted = price * (1-percent/100)
        prices_reduced[product] = round(discounted,2)


    return prices_reduced

















if __name__ == "__main__":
    print(f({'T-shirt': 19.99, 'Jeans': 49.99, 'Jacket': 89.99}, 10))
    print(f({'Hat': 15.99}, 20))