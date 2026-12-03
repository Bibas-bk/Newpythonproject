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

print("check the num is prime or not")
number=int(input("enter a number to check"))
if number<=1:
    print("number is not prime")
else:
    for x in range(2,number):
        if number%x==0:
            print("number is not prime")
            break
    else:
        print("number is prime")

#finding second largest number
number=[]
for i in range(10):
    i=int(input("enter a value"))
    number.append(i)
largest=number[0]
second_largest=0
for x in number:
    if x>largest:
        second_largest=largest
        largest=x
print("secondlargest=",second_largest)
