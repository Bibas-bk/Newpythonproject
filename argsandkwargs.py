#*args and **kwargs
def my_function(*kids):
    print(type(kids))
    print(kids[0])
    print(kids[2])
    print(kids)
my_function("ram","tobias","hari")
#combining *args with regular arguments
def my_greet(greet,*name):
    for x in name:
        print(greet,x)
my_greet("good Morning!","ram","shyam","jeevan")
#finding greatest num using *args in function
def largest(*number):
    if len(number)==0:
        return None
    max_num=number[0]
    for num in number:
        if num>max_num:
            max_num=num
    return max_num
print(largest(3,5,42,5,3,7,88))  
#**kwargs parameter allows a function to accept any number of keyword arguments
def my_func(**myargs):
    print("type",type(myargs))
    print(myargs["name"])
    print(myargs["age"])
    print(myargs)
my_func(name="bibas",age=18,city="kathmandu")

#using * to unpack the list items
def my_funct(a,b,c):
    return a*b*c
numbers=[1,2,4]
result=my_funct(*numbers)
print(result)
#unpacking dictionaries
def ram(fname,lname):
    print("hello",fname,lname)
details={"fname":"ram","lname":"bk"}
ram(**details)