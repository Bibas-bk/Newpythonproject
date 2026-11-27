print("***avalability of fruits****")
fruits=()
n=int(input("enter a number of fruits to enter"))
fal=[]
for x in range(n):
    fruit=input("enter a name of fruits")
    fal.append(fruit)
fruits=tuple(fal)    
print("check the availability of fruits in tuple")
check=input("enter a name of fruits you want to check")
if check in fruits:
    print(f"{check} is available in fruits")

#tuple slicing
number=(1,2,3,4,5,6,7,8,9,10)
print("print the first five elements")
print(number[:5])
print(f"the five last numbers are{number[-5:]}")
'''num=list(number)
num.sort(reverse=True)
number=tuple(num)
print(number)'''
print(number[::2])
print(number[::-1])
#find count duplicate elements
numbers = (10, 20, 30, 10, 40, 10, 20, 30, 10)

most_frequent = max(numbers, key=numbers.count)

print("Most frequent number:", most_frequent)
print("Frequency:", numbers.count(most_frequent))
for x in numbers:
    if numbers.count(x)>1:
        print(x)
#swap two variables
a=100
b=200
(a,b)=(b,a)
print(a)
print(b)
#print students details seperately
students = (
    ("Bibas", 20, 85),
    ("Ram", 21, 90),
    ("Hari", 19, 75)
)
for sublist in students:
    (name,age,marks)=sublist
    print("Name:", name)
    print("Age:", age)
    print("Marks:", marks)
    print("----------------")
