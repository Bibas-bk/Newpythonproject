def changecase(func):
    def myinner():
        return func().upper()
    return myinner
@changecase
def my():
    return "heelo"
print(my())
#with arguments
def changecase(func):
    def myinner(x):
        return func(x).upper()
    return myinner
@changecase
def demo(nam):
    return("Namaste"+nam)

print(demo("bibas"))