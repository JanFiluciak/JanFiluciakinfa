def f(card_number):
    if len(card_number) == 16:
        first_two = card_number[:2]
        last_four = card_number[-4:]
        changed = 10 * '*'
        
        

    return first_two + changed + last_four
print(f('5290312400019022'))