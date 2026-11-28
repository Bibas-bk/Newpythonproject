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