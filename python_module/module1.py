#importing the module from another file
import module as md
md.greeting("ram")
a=md.persondetails["name"]
b=md.persondetails["age"]
c=md.persondetails["roll"]

print(a)
print(b)
print(c)

#different built in modules in python
import platform
a=platform.system()
print(a)
x=dir(platform)
print(x)
b=platform.python_branch()
print(b)
print(platform.python_version())

#importing from module
from module import persondetails as person1
x=person1["name"]
print(x)