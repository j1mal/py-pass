from user_auth import userAuthScreen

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

choice = -111
print(userAuthScreenUI)
choice = int(input())

while choice not in [1,2,3]:
  print("Please choose a number 1-3.")
  print(userAuthScreenUI)
  choice = int(input())
  
userAuthScreen(choice)



       



  




    
    