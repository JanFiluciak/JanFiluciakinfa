login = 'joe'
password = 'password'
entered_login = input("Login:  ")
entered_password = input("Password: ")
if login == entered_login and password == entered_password:
    print(f"Welcome {login} You have succesfully logged in :)") 
    
else: 
    print("Incorret login or password")