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

#some built in function of lamda
fruits=["apple","ball","cat"]
demo=list(map(lambda x:x.upper(),fruits))
print(demo)#map() is used to applies a function to every item iterable
numbers=[1,2,3,4,5,6,7]
odd=list(filter(lambda x:x%2!=0,numbers))
print(odd)#filter is used to apply specific condition
details=[("ram",2),("shyam",4),("binod",5),("binas",1)]
details=sorted(details,key=lambda x:x[1])
print(details)#sorted() function can used a lamda as a key for sorting

