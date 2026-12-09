#displaying the function name before calling it
import functools
def demo(func):
    functools.wraps(func)
    def innner():
        
        print("Function started:",func.__name__)
        func()
    return innner
@demo
def ram():
    print("Hello,","pYthon!")

ram()