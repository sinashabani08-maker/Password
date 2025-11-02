#coded N3637 《■》KINGHacker《■》

#modluse of script
import subprocess

# banner2
subprocess.run(["python", "banner2.py"])

#color's
GREEN = '\033[1;32m'
RED = '\033[1;31m'
RESET = '\033[0m'

#menu
print (f'''\n{GREEN}

__________________________|
		          |
>------》[01]test pasword |
 	        	  |
 		          |
>------》[02]pasword	  |
        	 	  |
	               	  |
>-------》[03]PIN         |
		          |
	               	  |
>-------》[04]Help        |
	                  | 
   		  	  |
>-------》[05]Abot        |			      	          
__________________________|
''')

#porsesh
print (f"\n{RED} ")
age = int(input("your dastor>---------》"))

#script
if age <=1:
            subprocess.run(["python", "testpass.py"])

elif age <=2:
            subprocess.run(["python", "passlist.py"])

elif age <=3:
	        subprocess.run(["python", "PIN.py"])
	        
elif age <=4:
			subprocess.run(["python", "HELP.py"])

elif age <=5:
	         subprocess.run(["python", "Abot.py"])
	        
else:
	print (f'''\n{GREEN}
         	(\_._/)             
             ( o_o )            
            <)     )╯           
             /     \            

  ##################################
  #                                #
  #          NOT DASTOR            #
  #                                #
  ##################################''')