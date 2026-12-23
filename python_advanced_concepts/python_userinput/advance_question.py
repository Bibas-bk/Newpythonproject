print("Input validation")

y=True
while y==True:
    age=input("enter your age:")
    try:
        age=int(age)
        print("Age:",age)
        y=False
    except:
        print("please! enter a valid age")
print("Thank you!")

#Mutiple Students Records
no=int(input("How many student do you want to register"))
student_record=[]
for x in range(no):
    student={}
    student['name']=input('enter your name')
    student['age']=int(input('enter your age'))
    student['address']=input("enter your address")
    student_record.append(student)
print("\ndisplaying student records:")
for x in student_record:
    print(x)
