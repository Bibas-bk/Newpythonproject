import json
x='{"name":"ram","age":23,"city":"ktm"}'
y=json.loads(x)#it convert JSON string into python dictionary
print(y["name"])

#converting python dictionary into json
bookdetails={"name":"munamadan","author":"laxmi parsad devkota","price":350}
y=json.dumps(bookdetails)
print(y)