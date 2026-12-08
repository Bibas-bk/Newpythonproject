#creating a student dictionary
details={"name":"ram","age":19,"roll":1,"marks":45}
print(details)
#add and update
students={
    "ram":56,
    "shyam":57,
    "jeevan":67,
    "shreeram":89
}
students.update({"bibek":34})
students["shyam"]=67
print(students)

search=input("enter a name of student to search")
if search in students.keys():
    print(f"{search} is in dictionary")
else:
    print(f"{search}doesnot exist in dictionary")
highest=0
for x in students.values():
    if x>highest:
        highest=x
print("highest marks of student is :",highest)
rname=input("enter a name of student to remove from student")
students.pop(rname)
print(students)