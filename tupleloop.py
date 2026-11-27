tuple1=("hari","ramji","sita","hanuman")
for x in tuple1:
    print(x)
#index numbers in tuple using for loop 
tup=("area","dimensions","perimeter","radius")
for i in range(len(tup)):
    print(tup[i])
i=0
while i<len(tup):
    print(tup[i])
    i=i+1
#join two tuple using operator
tup1=(1,2,3,4,5)
tup2=(3,4,5,6,7,8)
tup3=tup1+tup2
print(tup3)
#muliply tuples 
fruits=("apple","banana","mango","cherry")
mytup=fruits*2
print(mytup)
print(mytup.count("apple"))#count is used to find how many times does the items repeat in tuple
print(mytup.index("mango"))