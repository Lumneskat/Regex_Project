#8 characters long
#one digit from 0-9
#upper and lowercase letters

import re

password = "Qwerty12345"

def isPasswordValid(password):

    passwordLength = len(password) >= 8

    passwordDigit = bool(re.search(r'\d', password))

    passwordUpper = bool(re.search(r'[A-Z]', password))

    passwordLower = bool(re.search(r'[a-z]', password))

    if passwordLength and passwordDigit and passwordUpper and passwordLower:
        print("Password VALID")
        return True
    else:
        print("Password INVALID")
        return False
    
isPasswordValid(password)