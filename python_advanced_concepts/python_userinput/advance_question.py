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

