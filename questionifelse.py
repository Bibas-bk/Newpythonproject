print("take a three angle as input")
angle1=float(input("enter a angle1"))
angle2=float(input("enter a angle2"))
angle3=float(input("enter a angle3"))
total=angle1+angle2+angle3
if total==180:
    if angle1<90 and angle2<90 and angle3<90:
        print("it is a  acute angle triangle")
    elif angle1==90 or angle2==90 or angle3==90:
        print("it is a right angle triangle")
    elif angle1>90 or angle2>90 or angle3>90:
        print("it is obtuse angle triangle")
    else:
        pass
else:
    print("Impossible triangle")

#the password detective
password=input("enter a password")
if len(password)>=8 and  any(char.isdigit() for char in password) and password=="password123":
    print("login sucessfully")
else:
    print("invalid password")

#the atm mystery
your_balance=10000
amount=int(input("enter amount for withdraw:"))
remain=your_balance-amount
if amount>0 and amount%500==0 and remain>=1000:
    print(f"withdraw sucessfully /n Your remaining balance is Rs {your_balance-amount}")
else:
    print("insufficient balance.thank you!")