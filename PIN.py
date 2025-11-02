#coded N782 《■》KINGHacker 《■》

#modluse of script
import random

#color's
GREEN = '\033[1;32m'
RED = '\033[1;31m'
RESET = '\033[0m'

#banner of script
print (f'''\n{RED}

       ██████╗ ██╗███╗   ██╗
       ██╔══██╗██║████╗  ██║
       ██████╔╝██║██╔██╗ ██║
       ██╔═══╝ ██║██║╚██╗██║
       ██║     ██║██║ ╚████║
       ╚═╝     ╚═╝╚═╝  ╚═══╝
          KINGHacker       
	
	''')
	
print (f'''\n{GREEN}''')
length = int(input("dastor your>----》 "))

password = ""
for _ in range(length):
    password += str(random.randint(0, 9))

print("password>------》", password)