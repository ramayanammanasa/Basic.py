import re

def check_password_strength(password):
    strength_level = 0
    if len(password) >= 8:
        strength_level += 1

    if re.search(r'[A-Z]', password):
        strength_level += 1

    if re.search(r'[a-z]', password):
        strength_level += 1

    if re.search(r'[0-9]', password):
        strength_level += 1
   
    if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        strength_level += 1

    if strength_level == 5:
        return "Strong"
    elif strength_level >= 3:
        return "Moderate"
    else:
        return "Weak"
password = "Manu123"
strength = check_password_strength(password)
print(f"The password '{password}' is {strength}.")
while 
