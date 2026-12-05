print("finding a sum of numbers in list ")
def sum(*numbers):
    sum=0
    for x in numbers:
        sum+=x
    return sum
print(sum(1,2,3,4))
#finding a second largest num using 
def secondlargest(*number):
    if len(number)==0:
        return None
    largest=number[0]
    secondlargest=number[0]
    for x in number:
        if x>largest:
            secondlargest=largest
            largest=x
            
    print(secondlargest)

secondlargest(1,2,3,4,5,6)
