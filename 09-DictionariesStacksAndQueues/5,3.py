translations = {
   'computer': 'komputer',
   'mouse': 'myszka',
   'keyboard': 'klawiatura',
   'printer': 'drukarka'
}

word = input("Enter word in english that u want to translat: ")

if word in translations:
    print(f"Translation is: {translations[word]}")
else: 
    print("Translation unavailable")