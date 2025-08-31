import random
import string

# User Input: Ask the user for desired password length
length = int(input("Enter the desired length of the password: "))

# Generate Password: Use letters, digits, and symbols
characters = string.ascii_letters + string.digits + string.punctuation
password = ''.join(random.choice(characters) for _ in range(length))

# Display the Password
print("Generated Password:", password)
