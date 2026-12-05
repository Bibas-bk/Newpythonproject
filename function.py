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
