import re


def check_password_strength(password):

    score = 0
    suggestions = []

    # Length
    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters")

    # Uppercase
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add uppercase letters")

    # Lowercase
    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add lowercase letters")

    # Numbers
    if re.search(r"\d", password):
        score += 1
    else:
        suggestions.append("Add numbers")

    # Special characters
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        suggestions.append("Add special characters")

    # Result
    if score <= 2:
        strength = "Weak Password"

    elif score <= 4:
        strength = "Medium Password"

    else:
        strength = "Strong Password"

    return strength, suggestions


print("=" * 50)
print("      Password Strength Checker")
print("=" * 50)

password = input("Enter your password: ")

strength, suggestions = check_password_strength(password)

print(f"\nPassword Strength: {strength}")

# Suggestions
if suggestions:
    print("\nSuggestions:")
    for item in suggestions:
        print(f"- {item}")