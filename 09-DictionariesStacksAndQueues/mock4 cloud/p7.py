
def f(accounts):
    count = 0
    correct_signs = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '_']
    for account in accounts:
        #print(account)
        username = account[0]
        password = account[1]
        username_correct = len(username) >= 6 and username.islower()
        password_correct = True
        if len(password) >= 8:
            for znak in password:
                if znak not in correct_signs and not znak.isalpha():
                    password_correct = False
            

            
        if password_correct and username_correct:
            count += 1
                       

            






    return count








if __name__ == "__main__":
    print(f([("johnsmith", "Pass_1234"), ("anna", "secret123"), ("kowalski", "short"), ("mary_jane", "Abc12345"), ("student", "P@ssw0rd!"), ("programmer", "abcdEFGH")]))