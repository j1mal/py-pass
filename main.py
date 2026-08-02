from user_auth import userAuthScreen
from user_auth import loadUserJson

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

userAuthScreenUI = r"""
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












#initial one time print 
print("Welcome to PyPass by J1mal.")
print("https://github.com/j1mal/py-pass")
print(lolfaceart)
loadUserJson() # TEST
choice = -111
print(userAuthScreenUI)
choice = int(input())

while choice not in [1,2,3]:
  print("< ------- NOTICE ------- >\n\n\n")
  print(f"ERROR SELECTING OPTION.")
  print("PLEASE SELECT 1 , 2 or 3.\n\n\n")
  print("< ------- NOTICE ------- />")
  print(userAuthScreenUI)
  choice = int(input())
  
userAuthScreen(choice)



       



  




    
    