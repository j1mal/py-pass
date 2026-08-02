
#from master_users import takenMasterUsers  # OLD CODE - replacing with users.json
from argon2 import PasswordHasher
import json


ph = PasswordHasher()





def loadUserJson():
    with open("data/users.json","r") as file:
        return json.load(file)

def writeUserJson(username, password_hash):
    with open("data/users.json", "r") as file:
        users = json.load(file)

    users[username] = {
        "password_hash": password_hash
    }

    with open("data/users.json", "w") as file:
        json.dump(users, file, indent=4)        
        
   

def userAuthScreen(inputVar):
    if inputVar == 1: # Registering
        # Details for new master a/c
        print("Creating a master account...")
        username = str(input("Username : "))

        takenMasterUsers = loadUserJson() # New update to make the IF and WHILE statements work using new users.json sys.
        if username in takenMasterUsers: 
            while username in takenMasterUsers: 
            
                print("Username taken. Try another.")
                username = str(input("Username : "))
        password = ph.hash(input("Password : "))
        writeUserJson(username,password)
        print("< ------- NOTICE ------- >\n\n\n")
        print(f"SUCCESSFULLY ADDED MASTER ACCOUNT '{username}' TO PY-PASS.")
        print("PLEASE SELECT '2' TO LOGIN TO YOUR NEW ACCOUNT.\n\n\n")
        print("< ------- NOTICE ------- />")







    
    





    