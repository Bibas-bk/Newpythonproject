import json
x='{"name":"ram","age":23,"city":"ktm"}'
y=json.loads(x)#it convert JSON string into python dictionary
print(y["name"])

#converting python dictionary into json
bookdetails={"name":"munamadan","author":"laxmi parsad devkota","price":350}
y=json.dumps(bookdetails)
print(y)

print(json.dumps(["apple","ball","cat"]))
print(json.dumps((1,2,3,4)))
print(json.dumps("hello"))
print(json.dumps(True))
print(json.dumps(None))
#indent is used to define the number of indents
z=json.dumps(bookdetails,indent=4,separators=(".","="))
print(z)
x = {
  "name": "nishan",
  "age": 30,
  "married": True,
  "divorced": False,
  "children": ("ram","shyam"),
  "pets": None,
  "cars": [
    {"model": "BMW 230", "mpg": 27.5},
    {"model": "Ford Edge", "mpg": 24.1}
  ]
}
y=json.dumps(x,indent=4,separators=(".","="),sort_keys=True)
print(y)