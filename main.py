# GOALS : 
# ASK IF CREATE MASTER ACCOUNT OR LOGIN
# IF CREATE : ASK USERNAME & PASS
# IF LOGIN : SAME
lolfaceart = r'''  , ; ,   .-'"""'-.   , ; ,
  \\|/  .'         '.  \|//
   \-;-/   ()   ()   \-;-/
   // ;               ; \\
  //__; :.         .; ;__\\
 `-----\'.'-.....-'.'/-----'
        '.'.-.-,_.'.'
000       '(  (..-'
            '-'
'''
loginMenu = r"""
╔══════════════════════════════════════╗
║          USER AUTHENTICATION         ║
╠══════════════════════════════════════╣
║                                      ║
║   [1] Register a new account         ║
║   [2] Login to existing account      ║
║   [3] Exit                           ║
║                                      ║
╚══════════════════════════════════════╝

Select an option (1-3):
"""








accessMethod = -1
userInput0 = -1

from master_users import takenMasterUsers 



print("Welcome to PyPass by J1mal.")
print("https://github.com/j1mal/py-pass")
print(lolfaceart)

while userInput0 not in (1,2,3):
    print(loginMenu)
    userInput0 = int(input())

username = 0
password = 0

if userInput0 == 1: # Registering
  # Details for new master a/c
  print("Creating a master account...")
  username = str(input("Username : "))

  if username in (takenMasterUsers):
    while username in (takenMasterUsers):
      print("Username taken. Try another.")
      username = str(input("Username : "))


  username = str(input("Password : "))
       



  




    
    