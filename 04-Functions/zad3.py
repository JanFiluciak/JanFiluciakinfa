def is_palindrom(text):
    lower = text.lower()
    no_space = lower.replace(" ", "")
    print(no_space)
    return no_space == no_space[::-1]
    

print(is_palindrom("k AJAk"))
#print(is_palindrom(kajak))
print(is_palindrom("Kobyla ma maly bok"))