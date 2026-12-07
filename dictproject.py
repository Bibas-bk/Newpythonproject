print("simple word frequency counter")
sentence=input("enter a sentence")
list1=sentence.split(" ")
counter=dict()
for x in list1:
    if x in counter:
        counter[x]+=1
    else:
        counter[x]=1
for x,y in counter.items():
    print(x,":",y)