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

Select an option (1-2):
"""








accessMethod = -1
userInput0 = -1



print("Welcome to PyPass by J1mal.")
print("https://github.com/j1mal/py-pass")
print(lolfaceart)

while userInput0 not in (1,2,3):
    print(loginMenu)
    userInput0 = int(input())





    
    