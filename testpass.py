#coded N7822 《■》KINGHacker《■》

#color's
GREEN = '\033[1;32m'
RED = '\033[1;31m'
RESET = '\033[0m'

#banner of script
print (f'''\n{RED}
	
████████╗███████╗███████╗████████╗███████╗ █████╗ ████████╗
╚══██╔══╝██╔════╝██╔════╝╚══██╔══╝██╔════╝██╔══██╗╚══██╔══╝
   ██║   █████╗  █████╗     ██║   █████╗  ███████║   ██║   
   ██║   ██╔══╝  ██╔══╝     ██║   ██╔══╝  ██╔══██║   ██║   
   ██║   ███████╗███████╗   ██║   ███████╗██║  ██║   ██║   
   ╚═╝   ╚══════╝╚══════╝   ╚═╝   ╚══════╝╚═╝  ╚═╝   ╚═╝   
	''')
print (f'\n{GREEN}')
	
import re

def check_password_strength(password):
    # Check password length
    length_error = len(password) < 8
    # At least one uppercase letter
    uppercase_error = re.search(r"[A-Z]", password) is None
    # At least one lowercase letter
    lowercase_error = re.search(r"[a-z]", password) is None
    # At least one digit
    digit_error = re.search(r"\d", password) is None
    # At least one special character
    special_char_error = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password) is None

    # Collect errors
    errors = [length_error, uppercase_error, lowercase_error, digit_error, special_char_error]

    if any(errors):
        print("\n❌ Weak password! Issues found:")
        if length_error:
            print("- Password should be at least 8 characters long")
        if uppercase_error:
            print("- Password should include at least one uppercase letter")
        if lowercase_error:
            print("- Password should include at least one lowercase letter")
        if digit_error:
            print("- Password should include at least one number")
        if special_char_error:
            print("- Password should include at least one special character (!@#$...)")
    else:
        print("\n✅ Strong password! Well done!")

# Run the program
if __name__ == "__main__":
    password = input("Enter a password to check: ")
    check_password_strength(password)