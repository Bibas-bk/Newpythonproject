#multiply table of any number
num=int(input("enter a value of num"))
i=1
while i<=10:
    mul=num*i
    print(f"{num}*{i}={mul}")
    i+=1
else:
    print("enter to valid num for a multiply table")

#else condition is used to  for a false condtion

#for loop in python
list1=[]
for x in range(6):
    x=int(input("enter a value of x"))
    list1.append(x)
print(list1)
#for loop in a character
string=input("enter a string")
for ch in string:
    print(ch)
    if ch=="s":
        continue
    elif ch==" ":
        break
else:
    print("please enter a valid string")

#range of for loop
for x in range(1,30,2):
    print(x)
else:
    print("enter a valid range")

#nested loop in python
num1=[1,2,3,4,5,6,7]
num2=[3,4,5,6,7,8,9]
for x in num1:
    for y in num2:
        print(x,y)
else:
    pass