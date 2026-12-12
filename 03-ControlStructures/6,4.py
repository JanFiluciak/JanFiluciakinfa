password = input('Enter your new password (at least 12 characters): ')

if len(password)<12:
    print("Password too short")
else:
    print("Good password your password is: ", password)