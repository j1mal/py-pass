
from master_users import takenMasterUsers 
from argon2 import PasswordHasher

username = 0
password = 0

ph = PasswordHasher()

def userAuthScreen(inputVar):
    if inputVar == 1: # Registering
        # Details for new master a/c
        print("Creating a master account...")
        username = str(input("Username : "))

        if username in takenMasterUsers:
            while username in takenMasterUsers:
                print("Username taken. Try another.")
                username = str(input("Username : "))
        password = ph.hash(input("Password : "))

        

        print("< ------- NOTICE ------- >\n\n\n")
        print(f"SUCCESSFULLY ADDED MASTER ACCOUNT '{username}' TO PY-PASS.")
        print("PLEASE SELECT '2' TO LOGIN TO YOUR NEW ACCOUNT.\n\n\n")
        print("< ------- NOTICE ------- />")

    
    





    