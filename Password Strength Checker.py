import re
def check_password_strength(password):
    strength = 0
    feedback = []
    if len(password) >= 8:
        strength += 1
    else:
        feedback.append("Password must contain 8 characters")
    #For uppercase
    if re.search(r'[A-Z]',password):
        strength += 1
    else:
        feedback.append("Password must contain an uppercase letter")
    #For lowercase letter
    if re.search(r'[a-z]',password):
        feedback.append("Password must contain a lowercase letter")
    #For special characters
    if re.search(r'[!@#$%^&*()_\-+=;<>?/]',password):
        strength += 1
    else:
        feedback.append("Password must contain a special character.")
    #For digits
    if re.search(r'[0-9]',password):
        strength += 1
    else:
        feedback.append("Password must contain a digit")
    if strength == 5:
        return "Strong password!"
    elif strength >= 3:
        return f"Medium password. Suggestions:{', '.join(feedback)}"
    else:
        return f"Weak password.Suggestion:{', '.join(feedback)}"
password = input("Enter your password:\n")
result = check_password_strength(password)
print(result)