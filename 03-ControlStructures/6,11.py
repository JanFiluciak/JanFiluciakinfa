starting_price = float(input("Enter starting price: "))
after_discount = float(input("Enter price after discount"))
discount = 0
if starting_price * 0.9 > after_discount:
    discount = round(((starting_price - after_discount)/starting_price)*100  , 2)
    final_disc = discount 
    print(f"buy the product \nStarting price is: {starting_price}, \nCurrent price: {after_discount} \nDiscount: {discount}%")
else: 
    print("not worth it")
