#short end elif condition
a=2
b=340
print("yes") if a>b else print("No")
#assign value to if...else condition
x=10
y=20
bigger=x if x>y else y
print("bigger",bigger)

username=input("enter a username")
displayname=username if username else "Guest"
print("welcome",displayname)
#python logic operators
print("use of and operator")
a=100
b=200
c=300
if a>b and a>c:
    print(f"{a}  is greatest num ")
elif b>c:
    print(f"{b} is greatest num")
else:
    print(f"{c} is greatest num")

print("use of or operator")
a=int(input("enter a value of a"))
b=int(input("enter a value of b"))
if a>b or a==b:
    print(f"{a} is a greater or equal to num ")

print("use of not operator")

x=input("enter a value of x")
y=input("enter a value of y")
if  not len(x)>len(y):
    print("hello")

#nested if statements
age=int(input("enter your age"))
has_license=True
if age>=18:
    if has_license:
        print("you can drive")
    else:
        print("you cannot drive")
else:
    print("you are nabalik")
#important concept nested if vs logical operator
temp=float(input("enter a temperature of surrounding"))
is_sunny=True
if temp>20:
    if is_sunny:
        print("perfect wether to bath")

if temp>20 and is_sunny:
    print("perfect weather to swim")
#pass operator is used to empty place where there in no condition in ifelse condition
num=int(input("enter a random num (1-100)"))
if num>100:
    print("invalid num selection")
elif num<0:
    pass
else:
    print("HELLO")