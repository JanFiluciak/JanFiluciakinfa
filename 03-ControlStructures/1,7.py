basic = 5000
total_salary = 0
is_bonus = input("Should employee receive bonus (Yes/Not): ")
bonus = float(input("Enter bonus that employee should receive(for example 15% == 0.15): "))

if is_bonus == "Yes":
    total_salary = basic + basic*bonus
    print("His salary equals: ", total_salary)
else:
    print(basic)
    
