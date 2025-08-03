# Random Password Generator

import random
import string

print("Password Generator")

try:
    length = int(input("Enter password length: "))
    complexity = input("Choose complexity (low/medium/high): ").lower()

    if complexity == "low":
        chars = string.ascii_lowercase
    elif complexity == "medium":
        chars = string.ascii_letters + string.digits
    elif complexity == "high":
        chars = string.ascii_letters + string.digits + string.punctuation
    else:
        print("Invalid complexity choice!")
        chars = string.ascii_letters

    password = ''.join(random.choice(chars) for _ in range(length))
    print("Generated password:", password)

except ValueError:
    print("Invalid input! Please enter a number for length.")