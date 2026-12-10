#demo of lamda function
x=lambda a:a+20
print(x(4))
#printing single and double using lambda function
def function1(n):
    return lambda a:a*n
mytriple=function1(3)
print(mytriple(10))
mydouble=function1(2)
print(mydouble(20))