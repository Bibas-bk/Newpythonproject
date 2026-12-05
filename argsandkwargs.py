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