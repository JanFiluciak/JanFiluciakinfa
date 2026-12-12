def f(array):
    #print(array)
    count = 0
    number = [1,2,3,4,5,6,7,8,9,0]
    for password in array:
        if len(password) >= 8 and len(password) <= 16:
            if " " not in password:
                has_upper = False
                has_lower = False
                has_digit = False
                for znak in password:
                    if znak.isupper():
                        has_upper = True
                    elif znak.islower():
                        has_lower = True
                    elif int(znak) in number:
                        has_digit = True
                if has_digit and has_lower and has_upper:
                    count += 1


    

                    



    return count









if __name__ == "__main__":
    print(f(["Abcdefg1", "aBcdefg1", "Short1A", "Valid Pass1", "XyZ12345678"]))