def f(palindrome):
    reverse = ""
    for znak in palindrome:
        reverse = znak + reverse
    if reverse == palindrome:
        return True
    else:
        return False
print(f('radark'))