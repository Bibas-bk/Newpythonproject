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