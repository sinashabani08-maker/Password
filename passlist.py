#coded N2728 《■》KINGHacker《■》

#color's'
GREEN = '\033[1;32m'
RED = '\033[1;31m'
RESET = '\033[0m'

print (f'''\n{RED}
██████╗  █████╗ ████████╗███████╗     ██╗     ██╗███████╗████████╗
██╔══██╗██╔══██╗╚══██╔══╝██╔════╝     ██║     ██║██╔════╝╚══██╔══╝
██████╔╝███████║   ██║   █████╗       ██║     ██║█████╗     ██║   
██╔═══╝ ██╔══██║   ██║   ██╔══╝       ██║     ██║██╔══╝     ██║   
██║     ██║  ██║   ██║   ███████╗     ███████╗██║███████╗   ██║   
╚═╝     ╚═╝  ╚═╝   ╚═╝   ╚══════╝     ╚══════╝╚═╝╚══════╝   ╚═╝     
''')
print (f"\n{GREEN}")

import random
import string

def generate_custom_password(length, required_chars):
    if length < len(required_chars):
        raise ValueError("Password length must be at least as long as required characters.")

    
    all_chars = string.ascii_letters + string.digits + "!@#$%^&*()-_=+[]{}|;:,.<>?/"

    
    available_chars = [c for c in all_chars if c not in required_chars]

    remaining_length = length - len(required_chars)

    
    if remaining_length > len(available_chars):
        raise ValueError("Cannot generate password: not enough unique characters available.")

    password = required_chars + random.sample(available_chars, remaining_length)
    random.shuffle(password)
    return ''.join(password)

def main():
    print("=== NON-REPEATING CUSTOM PASSWORD GENERATOR ===")
    
    try:
        length = int(input("Enter total password length (min 1): "))
        required = input("Enter characters that must appear in the password (no duplicates): ")

        max_passwords = 50
        count = int(input(f"How many passwords to generate? (max {max_passwords}): "))
        if count < 1 or count > max_passwords:
            print(f"Error: Count must be between 1 and {max_passwords}")
            return

      
        required_chars = list(dict.fromkeys(required))

        passwords = [generate_custom_password(length, required_chars) for _ in range(count)]

        filename = "unique_custom_passwords.txt"
        with open(filename, "w") as f:
            for pwd in passwords:
                f.write(pwd + "\n")

        print(f"\n{count} passwords generated and saved in '{filename}'")
    except ValueError as e:
        print("Invalid input:", e)

if __name__ == "__main__":
    main()