import json

def load_users():
    with open("login.json","r") as file:
      users=json.load(file)
    return users

