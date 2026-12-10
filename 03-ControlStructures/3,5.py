month = int(input("Enter number of month(1-12): "))
if month <= 12:
    if month % 2 == 0 and month >= 8:
        days = 31
        print("The number of days in the month is: ", days)
    elif month % 2 != 0 and month <= 7:
        days = 31
        print("The number of days in the month is: ", days)
    elif month == 2:
        days = 28
        print("The number of the days in the month is: ", days)
    else: 
        days = 30
        print("Te number of days in the monthis: ", days)
else: 
    print("There is no such a month:)")