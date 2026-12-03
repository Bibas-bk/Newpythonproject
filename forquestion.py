number=int(input("enter a value of num"))
count=0

while number!=0:
    number=number//10
    count+=1
print(f"the number contain{count} digits ")
print("reversing a number")
num1=int(input("enter a num to reverse"))
reversed=0
while num1!=0:
    digit=num1%10
    reversed=reversed*10+digit
    num1=num1//10
print(f"the reversed of num is {reversed}")
print("to check palindrome ")
if num1==reversed:
    print("number is palindrome")
else:
    print("number is not palindrome")