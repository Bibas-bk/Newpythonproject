#demo and basic of user input in python
print("enter your name:" ,end="")
name=input()
print(f"hello {name}")

def sum(a,b,c):
    return a+b+c

a=int(input("enter a value of a"))
b=int(input("enter a value of b"))
c=int(input("enter a value of c"))
x=sum(a,b,c)
print(x)

#validate input
y=True
while y==True:
    x=input("enter a number")
    try:
        x=float(x)
        y=False
    except:
        print("wrong input,please try again")

print("Thank you")