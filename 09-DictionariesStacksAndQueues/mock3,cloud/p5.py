def f(prices,cart):
    result = 0

    for product, quantity in cart.items():
        if product in prices:
            result += prices[product]*quantity


    return result



if __name__ == "__main__":
    prices = {'milk': 1.49, 'butter': 2.09, 'juice': 1.19, 'bread': 1.99}
    print(f(prices, {'juice': 3, 'bread': 1, 'milk': 2}))



    