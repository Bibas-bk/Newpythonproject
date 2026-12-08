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

#find duplicate in dictionary
data={"a":10,"b":20,"c":30,"d":10}
unique=[]
for x,y in data.items():
    if y  in unique:
        print(f"{y }is duplicate num")
    else:
        unique.append(y)

#converting two list in dictionary
list1=["ram","shyam","hari"]
list2=[1,2,3]
ram=dict(zip(list1,list2))#zip() is used to combine correspondig elements from two lists

print(ram)