import re   # re = regular expression (used for pattern checking)

def check_password_strength(password):
    # Check conditions one by one
    if len(password) < 8:
        return False
    if not re.search(r"[A-Z]", password):  # At least one uppercase
        return False
    if not re.search(r"[a-z]", password):  # At least one lowercase
        return False
    if not re.search(r"[0-9]", password):  # At least one digit
        return False
    if not re.search(r"[!@#$%&*?]", password):  # At least one special character
        return False
    
    return True  # All conditions passed


# ------------ Main program -------------
user_password = input("Enter a password to check strength: ")

if check_password_strength(user_password):
    print("✔ Strong Password! Good to go.")
else:
    print("❌ Weak Password! Make sure it has:")
    print("  • Minimum 8 characters")
    print("  • At least one uppercase letter (A-Z)")
    print("  • At least one lowercase letter (a-z)")
    print("  • At least one number (0-9)")
    print("  • At least one special character (! @ # $ % & * ?)")
