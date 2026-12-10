number1 = int(input("Enter number 1: "))
number2 = int(input("Enter second number: "))
operator = input("Enter your operator: ")

if operator == '+':
    result = number1 + number2
elif operator == '-':
    result = number1 - number2
elif operator == '*':
    result = number1 * number2
elif operator == '/':
    result = number1 / number2
else: print("UNKNOWN OPERATOR")



# print result
print(f'{number1} {operator} {number2} = {result}')