list1=["apple ","banana","mango","orange","pineapple"]
print(len(list1))
print(type(list1))
x=list(('1',2,3,4))
print(x)
print(list1[2:4])

num=[1,2,3,4]
num[1:3]=[5,6,7,8]
print(num)
num.insert(3,10)
print(num)
num[0]=10
print(num[1])
num.append(11)
print(num)
num.insert(1,23)
print(num)
#extend is use to append another list from one list
ls=[1,2,3,5]
ps=[245,35,6]
ls.extend(ps)
print(ls)
ls.remove(245)
print(ls)
ls.pop(2)#if i want to remove any kind of element with specific index then use pop
print(ls)
del ls[4]
print(ls)
del ls#del keyword is used to delete the entire the list
ps.clear()
print(ps)
list2=[1,2,3,4,5,6]
for i in list2:
    print(i)
for i in range(len(list2)): 
    print(list2[i])
i=0
while i<len(list2):
    print(list2[i])
    i=i+1 

#list comphersentation
"""list3=[1,2,3,4,5]
newlist=[x for x in list3 if 2 in x]
print(newlist)"""
newlist=[x for x in range(10)]
print(newlist)