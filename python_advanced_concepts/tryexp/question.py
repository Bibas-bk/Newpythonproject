#handling zero division error
num1=int(input("enter the num1"))
num2=int(input("enter the num2"))
result=0
try:
    result=num1/num2
    if num2==0:
     raise ZeroDivisionError
except ZeroDivisionError:
    print("cannot divide by zero")
else:
    print(result)