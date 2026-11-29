thisset={"apple","banana","cherry"}
print(thisset)
print(type(thisset))
fruits={"apple","ball","cat","apple"}
print(fruits)
demo={"ram","shyam","hari",True,1,0,False}#set treated the True as 1 and False as 0
print(demo)
print(len(demo))
#set datatypes
set1={'apple','banana','cat',"dog"}
set2={1,2,3,4,5}
set3={True,False,True,False}

print(type(set1))
print(type(set3))

thisdet=set(("ram",1,3,"hari"))
print(thisdet)
#access the item of set using forloop
set4={"mage","radhe","simla"}
for x in set4:
    print(x)
print("mage " in set4)
print("apple" not in set4)
#add items into set 
thist1={"apple","ball","cat","dog"}
thist1.add("eye")
print(thist1)
#update is used to combin two sets
set1={1,24,45,5}
set2={"ram","shayam","hari","bina"}
set1.update(set2)
print(set1)
#remove items from set
set1.remove("shayam")
set1.discard("bina")#remove can raise error if items isnot present in set but discard does not raise an error
set1.pop()#it can remove any items from set
print(set1)
set1.clear()
del set1
set45={"ram","shayam","biraj","simal"}
for x in set45:
    print(x)
#join of sets
set4={"mage","radhe","simla"}
set9=set45.union(set4)
print(set9)
set45.update(set9)
set5=set45|set9
set5=set9.union(set5,set3)
tupl1=(1,2,3,4,5)
z=set3.union(tupl1)
seta={1,2,3,4,5}
setb={1,5,6,7,8}
inter=seta.intersection(setb)
inter1=seta & setb
print(inter1)
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set1.intersection_update(set2)

print(set1)

print(set1.difference(set2))
name=set1-set2
print(name)
print(set1.difference_update(set2))
print(set1.symmetric_difference(set2))
x = frozenset({"apple", "banana", "cherry"})
print(x)
print(type(x))
print(name.isdisjoint)