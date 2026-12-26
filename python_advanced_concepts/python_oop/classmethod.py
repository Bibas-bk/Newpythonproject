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

print("modifying the properties of an object")
class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def celebrate_birthday(self):
        self.age+=1
        print(f"Happy birthday! Now your are {self.age} years old")

p1=Person("Bibas",18)
p1.celebrate_birthday()