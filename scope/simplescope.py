#python scope
def myfunc():
    x=300#x variable has local scope
    print(x)

myfunc()

#global scope
x=200
def demo():
    print(x)
demo()
print(x)
#same name variables inside and outside function
name=input("enter your name")
def demo1():
    name=input("enter your local name")#this name has a local scope
    print(name)
demo1()
print(name)#it has local scope

#changing variable into a global scope
def change():
    global x
    x=3000
    print(x+5)
change()
print(x)
#nonlocal keyword
def myfunc():
    x=23
    def ram():
        nonlocal x
        x=24
    ram()
    return x

print(myfunc())

#tHE legb rule
x="ram"
def outer():
    x="bk"
    def inner():
        x="inner"
        print(x)
    inner()
    print(x)
outer()
print(x)