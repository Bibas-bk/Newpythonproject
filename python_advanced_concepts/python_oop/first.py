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
    pass
