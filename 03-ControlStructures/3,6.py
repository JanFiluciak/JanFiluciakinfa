month = int(input("Enter month number(1-12): "))
day = int(input("Enter day of the month: "))
day_ok = False
if month <= 12:
    if month >= 8 and month % 2 == 0:
        if day>=1 and day<=31:
            day_ok = True
    elif month <= 7 and month % 2 != 0:
        if day >= 1 and day <= 31:
            day_ok = True
    elif month == 2:
        if day >= 1 and day <= 28:
            day_ok = True
    elif month < 7 and month % 2 == 0:
        if day >= 1 and day <= 30:
            day_ok = True
    elif month > 7 and month % 2 != 0:
        if day >= 1 and day <= 30:
            day_ok = True
    else: 
        print("nie ma takiego dnia")
    
else:
    print("Nie ma takiego numeru miesiaca")
message = f'Day {day} for the month {month}'
if day_ok:
    print(f'{message} is correct ')
else:
    print("There is no suck a day for the month")