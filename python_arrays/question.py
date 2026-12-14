#Printing a list into reverse order
numbers=[10,20,30,40,50]
myit=sorted(iter(numbers),reverse=True)
reversed=[]
for x in myit:
    reversed.append(x)
print(reversed)
