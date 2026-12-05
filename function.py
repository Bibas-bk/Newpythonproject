def my_function():
    print("hello i am python language")

my_function()
#simple example to convert celsius to fahrenheit
def convert(f):
    return (f-32)*5/9
print(convert(45))
print(convert(76))
#difference between function and arguments
def demo(name):#name is a parameters
    print("hello",name)
demo("bibas")#bibas is an arguments
#keywords arguments in python
def my_name(animal,name1):#it is shortend as kwargs
    print(animal)
    print(name1)

my_name(animal="cow",name1="hari")#it use a key value arguments
#different types of data
def demo2(fruits):
    for fruit in fruits:
        print(fruit)

my_fruits=["apple","ball","cat","dog"]
print(demo2(my_fruits))
#passing a dictionary
def ram(details):
    print("name:",details["name"])
    print("age:",details["age"])
dict1={"name":"ram","age":23}
ram(dict1)
#function returning a tuple
def shyam():
    return (10,30)
x,y=shyam()
print(x)
print(y)
#* this can be added before the arguments to specify there is only one arguments
def ranom1(*,name):
    print(name)
ranom1(name="bibas")