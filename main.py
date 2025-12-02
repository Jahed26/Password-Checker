import string

def check_password_strength(password):
    strength = 0
    criteria = []

    if len(password) >= 8:
        strength += 1
        criteria.append("Good length")
    else:
        criteria.append("Password should be at least 8 characters long")

    if any(c.islower() for c in password):
        strength += 1
        criteria.append("Contains lowercase letters")
    else:
        criteria.append("Add some lowercase letters")

    
    if any(c.isupper() for c in password):
        strength += 1
        criteria.append("Contains uppercase letters")
    else:
        criteria.append("Add some uppercase letters")

    
    if any(c.isdigit() for c in password):
        strength += 1
        criteria.append("Contains numbers")
    else:
        criteria.append("Add some numbers")

   
    special_characters = string.punctuation
    if any(c in special_characters for c in password):
        strength += 1
        criteria.append("Contains special characters")
    else:
        criteria.append("Add some special characters (!@#$%)")

   
    if strength <= 2:
        strength = "Weak"
    elif strength == 3 or strength == 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, criteria


password = input("Enter a password to check strength: ")
strength, criteria = check_password_strength(password)

print("\nPassword Strength:", strength)
print("Details:")
for line in criteria:
    print(">", line)
