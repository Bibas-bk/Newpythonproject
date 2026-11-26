words = ["Python", "", "is", "", "easy"]
result=" ".join([x for x in words if x != ""])
print(result)
list1 = ["banana", "apple"]
list2 = ["mango", "orange"]
list1.extend(list2)
list1.sort()
print(list1)
list1 = [10, 20, 30, 40]
list2 = [30, 40, 50, 60]
list1.extend(list2)
list1=[x for i,x in enumerate(list1) if x  in list1[:i]]
print(list1)
list=[1,2,3,5]
list.append(10)
list.clear()
list=list1.copy()
x=list.count(1)
print(list)
print(list.index(30))
list.insert(2,24)
list.pop(2)
print(list)

