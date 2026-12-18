import json
from pathlib import Path

def load_users():
    with open(Path(__file__).with_name("login.json"),"r") as file:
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
      with open(Path(__file__).with_name("login.json"),"w")as file:
         json.dump(users,file,indent=4)
      print("registration successful!")

def login():
   users=load_users()

   username=input("Enter your username")
   password=input("Enter your password")

   if username in users and users[username]==password:
      print("login successfully!")
   else:
      print("invalid username or password")

while True:
    print("\n----- LOGIN SYSTEM -----")
    print("1. Register")
    print("2. Login")
    print("3. Exit")

    choice =input("enter your choice")
    match choice:
       case "1":
          registration()
          break
       case "2":
          login()
          break
       case "3":
          exit
       case _:
          print("invalid choice")
          