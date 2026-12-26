class calculator:
    def add(self,a,b):
        return a+b
    def sub(self,a,b):
        return a-b
    def mul(self,a,b):
        return a*b
    def div(self,a,b):
        try:
            result=a/b
            if b==0:
                raise ZeroDivisionError
        except:
            print("cannot divide by zero")
        else:
            return result

c1=calculator()
print(c1.add(2,3))
print(c1.sub(3,4))
print(c1.mul(2,3))
print(c1.div(2,0))
