def password_strength(password):

    for i in range(len(password)):
        if password[i] in ["@", "$", "£"]:
            contains_special_char = True
            break

        else:
            contains_special_char = False

    if len(password) < 6 or not contains_special_char or password.islower():
        return "Weak"

    elif 6 <= len(password) <= 10 and contains_special_char and not password.islower():
        return "Medium"
    
    elif len(password) > 10 and contains_special_char and not password.islower():
        return "Strong"


password = input("Please enter a password: ")

password_strength = password_strength(password)

print("Your password is:", password_strength)