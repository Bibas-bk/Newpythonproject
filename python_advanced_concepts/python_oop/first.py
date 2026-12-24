#creating a class in python
class myclass:
    def __init__(self,total_students):
        self.total_students=total_students
    def display(self):
        print(f"There are {self.total_students} no of students  ")



#creating object of class 
c1=myclass(34)
print(c1.display())
del c1 #deleting the object of class
#creating multiple class of objects
c2=myclass(34)
c3=myclass(45)
print(c2.display())
print(c3.display())

class car:#creating pass with out any content
    def __init__(self,model,mYear,Name="BMW"):
        self.Name=Name
        self.model=model
        self.mYear=mYear
    def start(self):
        print("engine starts")
    def stop(self):
        print("engine stops")
    def details(self):
        print("Name:",self.Name)
        print("Model:",self.model)
        print("Manufacture Year:",self.mYear)


c1=car("M4",2009)
print(c1.start())
print(c1.details())
print(c1.stop())
#we can call another method within the class using self
class Person:
    def __init__(self,name):
        self.name=name
    def greet(self):
        return "Hello" + self.name
    def welcome(self):
        message=self.greet()
        print(message + "welcome to our page")

p1=Person("Ram")
p1.welcome()        
