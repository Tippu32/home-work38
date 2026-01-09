password = input("Enter your password: ")

strength = 0

if len(password) >= 8:
    strength += 1

if any(char.isdigit() for char in password):
    strength += 1

if any(char.isupper() for char in password):
    strength += 1

if any(char in "!@#$%^&*" for char in password):
    strength += 1

if strength == 1:
    print("Password strength: Weak")
elif strength == 2:
    print("Password strength: Moderate")
elif strength == 3:
    print("Password strength: Strong")
elif strength == 4:
    print("Password strength: Very Strong")
else:
    print("Password strength: Very Weak")
