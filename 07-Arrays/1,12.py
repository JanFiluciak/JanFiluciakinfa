categories = ["Food", "Transport", "Rent","Entertainment"]
expenses = [500, 150, 1000, 200]

max_expense = max(expenses)
max_expense_index = expenses.index(max_expense)
max_expense_category = categories[max_expense_index]
print(f"the most expensive category is {max_expense_category}")