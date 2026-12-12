def f(palindrome):
    reverse = ""
    for znak in palindrome:
        reverse = znak + reverse
        if palindrome == reverse:
            return True
          


    return False

if __name__ == "__main__":
    print(f('rucham ci stara'))