thisdict={
    "brand":"ford",
    "model":"Mustang",
    "year":1964,
    "colors":["red","green","black","blue"]
    
}
print(thisdict)
print(type(thisdict))
print(thisdict["brand"])
#dictionary items are ordered ,changeable and do not allow duplicates
print(len(thisdict))
print(thisdict["colors"])
#dict() is a constructor to make a dictionary
thisdict1=dict(name="john",age=23,country="mexico")
print(thisdict1)
details={
    "name":"ram",
    "age":16,
    "gender":"male",
    "nationality":"nepali"
}
x=details["name"]
print(x)
#we can also use get method to acess value
x=details.get("age")
k=details.keys()
print(k)
v=details.values()
print(v)
#changing directly
details["name"]="sita"
print(v)
#items()method will return each item in a dictionary as tuples in a list
m=details.items()
print(m)
#checking a condition
if "name" in details:
    print("yes it is present")

#update() is used to change and replace to new value in dictionary
details.update({"gender":"female"})
#it is also used to add new key value in dictionary
details.update({"Dob":"2064/10/17"})
print(details)