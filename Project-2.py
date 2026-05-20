# Name           : Chagam Riteeswar Reddy
# ID             : CDS/2025/1125
# Collaborators  : Riteeswar


import string

ascii_chars = string.printable

def check_strength(password):
    length = len(password)
    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False

    for ch in password:
        if(ch.isupper()):
            has_upper = True
        elif(ch.islower()):
            has_lower = True
        elif(ch.isdigit()):
            has_digit = True
        else:
            has_special = True

    score = 0
    if(length >= 8):
        score += 1
    if(has_upper):
        score += 1
    if(has_lower):
        score += 1
    if(has_digit):
        score += 1
    if(has_special):
        score += 1

    if(score <= 2):
        return f"Your password is Weak"
    elif(score == 3 or score == 4):
        return f"Your password is Moderate"
    else:
        return f"Your password is Strong"

# ------------- Main function for cracking the password --------------------
def crack_password(password):
    guess = ""
    attempts = 0

    for i in range(len(password)):
        for ch in ascii_chars:
            attempts += 1
            if(ch == password[i]):
                guess += ch
                break
    return guess, attempts

# ------------------------------ Main Function -------------------------------
password = input("Enter your password: ")

strength = check_strength(password) # ------------------- Strength of Password
print("Password Strength:", strength)

cracked, attempts = crack_password(password)

print("Cracked Password:", cracked)
print("Total Attempts:", attempts)