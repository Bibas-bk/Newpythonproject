import json

def load_users():
    with open("login.json","r") as file:
      users=json.load(file)
    return users

def registration():
   users=load_users()

   username=input("enter the username")
   password=input("enter the password")

   if username in users:
      print("username already exists")
   else:
      users[username]=password
      with open("login.json","w")as file:
         json.dump(users,file,indent=4)
      print("registration successful!")

