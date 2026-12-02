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