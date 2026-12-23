student=dict()
student["name"]=input("enter your name")
student["age"]=input("Enter your age")
student["Address"]=input("Enter your address")
student["phone"]=input("enter your phone")
student["Email"]=input("enter your email")
print(student)
import re
match re.fullmatch(r"b.*s", student["name"], re.IGNORECASE):
    case result if result is not None:
        print("name of student matches a pattern")     
match re.fullmatch(r'^(?:\+977)?9[78]\d{8}$',student['phone']):
    case result if result is not None:
        print("valid phone num")

match re.fullmatch(r'^[a-z]+\@gmail+\.com$',student['Email']):
   case result if result is not None:
       print("valid email")


 

