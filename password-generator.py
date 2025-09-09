import random
import string

# Password Generator in Python

print("=== Password Generator ===")

# Step 1: Take user input for password length
length = int(input("Enter the desired length of the password: "))

print("\nChoose password complexity:")
print("1. Only Letters")
print("2. Letters and Numbers")
print("3. Letters, Numbers, and Special Characters")

choice = input("Enter choice (1/2/3): ")

# Step 2: Select character set based on user choice
if choice == '1':
    characters = string.ascii_letters  # a-z, A-Z
elif choice == '2':
    characters = string.ascii_letters + string.digits  # a-z, A-Z, 0-9
elif choice == '3':
    characters = string.ascii_letters + string.digits + string.punctuation
else:
    print("\nInvalid choice! Defaulting to option 3 (Strong Password).")
    characters = string.ascii_letters + string.digits + string.punctuation

# Step 3: Generate random password
password = ''.join(random.choice(characters) for _ in range(length))

# Step 4: Display the password
print("\nGenerated Password:", password)
