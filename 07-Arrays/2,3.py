
monthly_expenses = [
   [200, 50, 100],  
   [180, 60, 110],  
   [220, 55, 105],  
   [210, 65, 95] ]
total_sum = 0
week_sum = 0

for week in monthly_expenses:
    for number in week:
        total_sum += number

for week in monthly_expenses:
    week_sum = sum(week)
    

print(total_sum)
print(week_sum)


print('MONTHLY EXPENSES')
print('----------------')
print('Food:',)
print('Transport:',...)
print('Utilities:',...)
print('Week 1:',...)
print('Week 2:',...)
print('Week 3:',...)
print('Week 4:',...)
print('---------------')
print('TOTAL:',...)