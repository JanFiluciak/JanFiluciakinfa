plain_text = 'The early bird catches the worm '
encrypted_text = '' 

for znak in plain_text:
    text = ord(znak)
    text = text + 5
    encrypted_sign = chr(text)
    encrypted_text = encrypted_text + encrypted_sign
print(plain_text)
print(encrypted_text)