vat = 23/100
amount = float(input('Podaj od jakiej kwoty chcesz odprowadzic podatek vat: '))
how_much_they_robbed = amount*vat
after_robbery = amount - how_much_they_robbed

print(f'Kwota ktora podales: {amount}, kwota ktora zajebali: {after_robbery} , kwota ktora zostawili: {how_much_they_robbed}')