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

#decorators with arguments
def changecase(n):
    def changecase(func):
        def inner():
            if n==1:
                a=func().upper()
            else:
                a=func().lower()
            return a
        return inner
    return changecase


@changecase(0)
def demmo():
    return "eHllo"
print(demmo())
#preserving function meta data
import functools
def changecase(func):
    @functools.wraps(func)
    def inner():
        return func().upper()
    return inner
@changecase
def details():
    print("name:ram,age:18")
print(details.__name__)