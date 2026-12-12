number = int(input("Enter how many products u buying: "))
price = int(input("Enter price of the product: "))
final = 0 
if number < 2:
    final = number*price
    print("the price is: ", final)
elif number > 2:
    final = 2*price + (number-2)*(price*0.75)
    print("The price is: ", final)