print("format printing555")
print(f"LEFT{'CENTER':^20}RIGHT")
student={}
student["name"]=input('enter your name')
student["age"]=int(input('enter your age'))
student["address"]=input('enter your address')
student["phone"]=input('enter your phone')

message=f"Not provided"
if student["name"] is None:
    print(message)
else:
    print(student["name"])


if student["age"] is None:
    print(message)
else:
    print(student["age"])

if student["address"] is None:
    print(message)
else:
    print(student["address"])
    
if student["phone"] is None:
    print(message)
else:
    print(student["phone"])

print(student)