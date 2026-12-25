print("python class properties")
class person:
    species="human"
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def display(self):
        print("Name",self.name)
        print("Age:",self.age)

p1=person("Ram",34)
p1.display()
print("directly accessing the properties")
print(p1.name)
print(p1.age)
print("modifying the properties of object")
p1.name="binod"
p1.age=18
del p1.age
p1.age=34
print(p1.age)
print(p1.species)
person.species="robot"
print("adding new properties of object")
p1.dob="2064/10/17"
print(p1.dob)

