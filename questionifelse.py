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
#ultimate logic challenge
a=int(input("enter a value of a"))
b=int(input("enter a value of b"))
c=int(input("enter a value of c"))
d=int(input("enter a value of d"))
total=a+b+c+d
if (a%2==0+b%2==0+c%2==0+d%2==0)==2 and total>100 and (a%7==0 or b%7==0 or c%7==0 or d%7==0) and (a!=b and a!=c and a!=d and b!=c and b!=d and c!=d) and a!=(min(a,b,c,d)):
    print("it is super number")
else:
    print("normal number")