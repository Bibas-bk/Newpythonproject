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
#shopping cart system
def details(name,*prices,**details):
    print("Name:",name)
    print("Product details:")
    for key,value in details.items():
        print(f"{key}:{value}")
    total=0
    for x in prices:
        total+=x
    print("Your total bill is:",total)
    discount=15/100
    
    final=total-total*discount
    print("your final bill after discount is:",final)
details("ram",45,100,20,350,200,name1="noodles",
        mfg_date=2026,
        exp_date="best before 12 months",
        price=20)