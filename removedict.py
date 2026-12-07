car={
    "brand":"BMW",
    "model":"m4",
    "year":2024
}
car.pop("brand")
print(car)
car.update({'engine':"4cylinder"})
print(car)
print(car.get("brand"))
car.popitem()
print(car)
del car["year"]
print(car)
car.clear()
#loop through dictionary
bookdata={"name":"gitanjali","author":"ram babu paneru","published":2007,"price":250}
for x in bookdata:
    print(x)
for x in bookdata:
    print(bookdata[x])
#we can also use keys() and values()method to print keys and values
for x in bookdata.keys():
    print(x)
for x in bookdata.values():
    print(x)
for x,y in bookdata.items():
    print(x,":",y)
#copy a dictionary
animal={"name":"dog","color":"white","type":"German shepherd"}
demo=animal.copy()
print("demo")#i make a copy of dictionary using dict
#we can use dict()constructor also
demo1=dict(animal)
print(demo1)
#nested dictionary in python
students={
    "students1":{
        "name":"ram","roll":1
    },
    "students2":{
            "name":"seema","roll":2
        },
        "students3":{
                "name":"safal","roll":3
            },
        "students1":{
                "name":"shiva","roll":4
            }
        
    

}
print(students["students1"]["roll"])
print(students["students3"]["name"])
#loop in nested dictionary
for x ,obj in students.items():
    print(x)
    for j in obj:
        print(j+":",obj[j])